# -*- coding: utf-8 -*-
"""Minimum feedback arc set (v2.1 §C1 core primitive, S1 second
installment).

The layered path's historical cycle breaking is a DFS first-visit rule
(``layout_auto._cycle_break``) — deterministic but blind to the global
arc count.  §C1 (CC round-2 #7) prescribes the subset-DP exact minimum
feedback arc set for small graphs (n <= 20 — "毫秒级" at the quality
band): the FEWEST arcs whose reversal makes the graph acyclic.  The
reversal is LAYOUT-ONLY scaffolding — the DSL's causal direction and
arrowheads are never touched (owner red line; the delivered edge keeps
its declared direction).

Exact DP (n <= ``EXACT_CAP``): over linear orders, f(S) = cost of the
best order of subset S =
    min over v in S of f(S \\ {v}) + |arcs(v -> S \\ {v})|
(v placed LAST among S: every arc leaving v into the rest goes
backward).  f(∅) = 0; the answer is f(V) and the backward arcs of the
reconstructed order are the minimum feedback set.  Bitmask
formulation, deterministic transition order (node declaration order).

Beyond the cap: Eades–Lin–Smyth greedy (sinks, then sources, then the
max (out-in) node inside the remaining subgraph) — 1/4-approximation
classics, deterministic by declaration order.

Pure function library: no engine imports, no global state.
"""
from typing import Dict, List, Set, Tuple

EXACT_CAP = 14             # 2^14 subsets ≈ 16K — Python-comfortable


def _out_masks(nodes: List[str], edges) -> Dict[str, int]:
    idx = {v: k for k, v in enumerate(nodes)}
    out = {v: 0 for v in nodes}
    for e in edges:
        a, b = (e[0], e[1]) if isinstance(e, tuple) else (e.a, e.b)
        if a in idx and b in idx:
            out[a] |= 1 << idx[b]
    return out


def _dp_order(nodes: List[str], edges) -> Tuple[List[str], Set[int]]:
    """Exact minimum-feedback linear order via subset DP.  Returns
    (order, set of edge indices whose (a,b) runs backward)."""
    n = len(nodes)
    idx = {v: k for k, v in enumerate(nodes)}
    out = _out_masks(nodes, edges)
    full = (1 << n) - 1
    INF = float("inf")
    f = [INF] * (full + 1)
    choice = [-1] * (full + 1)
    f[0] = 0
    # subset DP over increasing popcount (iterating all masks in
    # increasing integer order suffices: S \ {v} < S always)
    for S in range(1, full + 1):
        best = INF
        arg = -1
        for k in range(n):
            if not (S >> k) & 1:
                continue
            rest = S & ~(1 << k)
            v = nodes[k]
            # arcs from v into the rest = backward cost when v is last
            cost = f[rest] + bin(out[v] & rest).count("1")
            if cost < best:
                best = cost
                arg = k
        f[S] = best
        choice[S] = arg
    # reconstruct: v chosen for S sits LAST in S
    order = []
    S = full
    while S:
        k = choice[S]
        order.append(nodes[k])
        S &= ~(1 << k)
    order.reverse()            # first-placed first
    pos = {v: i for i, v in enumerate(order)}
    back = set()
    for ei, e in enumerate(edges):
        a, b = (e[0], e[1]) if isinstance(e, tuple) else (e.a, e.b)
        if a in pos and b in pos and pos[a] > pos[b]:
            back.add(ei)
    return order, back


def _els_order(nodes: List[str], edges) -> Tuple[List[str], Set[int]]:
    """Eades–Lin–Smyth greedy (deterministic by declaration order)."""
    remaining = list(nodes)
    order = []
    edges_left = [e for e in edges]
    while remaining:
        rem = set(remaining)
        # 1. sinks first
        progressed = True
        while progressed:
            progressed = False
            for v in list(remaining):
                if not any((b == v and a in rem and a != v)
                           for (a, b) in edges_left):
                    order.append(v)
                    remaining.remove(v)
                    edges_left = [(a, b) for (a, b) in edges_left
                                  if a != v]
                    progressed = True
        rem = set(remaining)
        # 2. sources next
        progressed = True
        while progressed and remaining:
            progressed = False
            for v in list(remaining):
                if not any((a == v and b in rem and b != v)
                           for (a, b) in edges_left):
                    order.append(v)
                    remaining.remove(v)
                    edges_left = [(a, b) for (a, b) in edges_left
                                  if b != v]
                    progressed = True
        rem = set(remaining)
        if not remaining:
            break
        # 3. max (out-in) node inside the cycle subgraph
        best_v = None
        best_delta = None
        for v in remaining:
            outd = sum(1 for (a, b) in edges_left if a == v and b != v)
            ind = sum(1 for (a, b) in edges_left if b == v and a != v)
            delta = outd - ind
            if best_delta is None or delta > best_delta:
                best_delta = delta
                best_v = v
        order.append(best_v)
        remaining.remove(best_v)
        edges_left = [(a, b) for (a, b) in edges_left if b != best_v]
    pos = {v: i for i, v in enumerate(order)}
    back = set()
    for ei, (a, b) in enumerate(edges):
        if a in pos and b in pos and pos[a] > pos[b]:
            back.add(ei)
    return order, back


def min_feedback_arc_set(nodes, edges, exact_cap: int = EXACT_CAP):
    """Minimum feedback arc set.  Returns (backward_edge_index_set,
    method) — method ∈ {"dp-exact", "els-greedy"}; empty set for an
    acyclic input (the DP handles it at zero cost)."""
    nodes = list(nodes)
    es = [(e[0], e[1]) if isinstance(e, tuple) else (e.a, e.b)
          for e in edges]
    if len(nodes) > exact_cap:
        return _els_order(nodes, es)[1], "els-greedy"
    return _dp_order(nodes, es)[1], "dp-exact"


def is_acyclic(nodes, edges) -> bool:
    """Kahn topsort acyclicity test (deterministic by declaration
    order)."""
    nodes = list(nodes)
    es = [(e[0], e[1]) if isinstance(e, tuple) else (e.a, e.b)
          for e in edges]
    indeg = {v: 0 for v in nodes}
    adj = {v: [] for v in nodes}
    for (a, b) in es:
        if a in indeg and b in indeg:
            indeg[b] += 1
            adj[a].append(b)
    queue = [v for v in nodes if indeg[v] == 0]
    seen = 0
    while queue:
        v = queue.pop(0)
        seen += 1
        for u in adj[v]:
            indeg[u] -= 1
            if indeg[u] == 0:
                queue.append(u)
    return seen == len(nodes)
