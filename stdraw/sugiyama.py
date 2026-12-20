# -*- coding: utf-8 -*-
"""Sugiyama phase-2 ordering sweeps (v2.1 §C2, S1 second installment).

The layered path's historical in-row ordering is a local hill-climb
(``layout_auto._reorder_rows``: pairwise-neighborhood descend).  §C2
mandates the full five-stage Sugiyama pipeline as the layered-grid
prior; this module lands phase 2's GLOBAL move — barycenter sweeps —
as an additional ordering candidate.  It and the local climb are
complementary: the barycenter reads every neighbor position at once
(global positional mean), the climb only adjacent swaps (local).

Mechanics (deterministic, no RNG):
  - down sweep: rows 1..R-1, each node sorted by the mean INDEX of its
    neighbors in the row above (current indices), ties by node id;
  - up sweep: rows R-2..0, symmetric against the row below;
  - neighbors in non-adjacent rows do not participate (the classic
    barycenter caliber on the layered grid);
  - nodes with no neighbors in the adjacent row keep their own current
    index as barycenter (no free drift);
  - ``sweeps`` down+up rounds (default 4 — the literature's usual
    bound; measured: converged by round 2 on the n10 corpus).

Pure function library: rows in (top-to-bottom partition), rows out;
same partition of nodes, no positions involved.
"""
from typing import Dict, List


def barycenter_rows(rows: List[List[str]], edges, sweeps: int = 4,
                    positions: Dict[str, float] = None):
    """Phase-2 ordering sweeps on an existing row assignment.

    rows: [[node, ...], ...] top to bottom.  edges: iterable of
    (a, b) tuples (or Edge objects — only endpoints are read).
    positions: optional {node: x} — the POSITIONAL barycenter caliber
    (neighbor x-mean from the solved geometry instead of the in-row
    index).  The index caliber is a fixed point on many incumbents; the
    positional caliber carries the polish geometry and can still move
    them.  Returns new rows (same partition, deterministic order)."""
    es = [(e[0], e[1]) if not hasattr(e, "a") else (e.a, e.b)
          for e in edges]
    rows = [list(r) for r in rows]
    neighbors: Dict[str, List[str]] = {v: [] for r in rows for v in r}
    for (a, b) in es:
        if a in neighbors and b in neighbors and a != b:
            neighbors[a].append(b)
            neighbors[b].append(a)
    for v in neighbors:
        neighbors[v] = sorted(set(neighbors[v]))

    row_of = {}
    for r, vs in enumerate(rows):
        for v in vs:
            row_of[v] = r

    def _sweep(r, direction):
        cur = rows[r]
        if len(cur) < 2:
            return
        adj_r = r + direction
        if adj_r < 0 or adj_r >= len(rows):
            return
        if positions is not None:
            # positional caliber: neighbor X from the solved geometry
            pos = {v: float(positions.get(v, i))
                   for i, v in enumerate(rows[adj_r])}
        else:
            pos = {v: i for i, v in enumerate(rows[adj_r])}
        keyed = []
        for i, v in enumerate(cur):
            ns = [pos[u] for u in neighbors[v] if u in pos]
            bary = (sum(ns) / len(ns)) if ns else float(i)
            keyed.append((bary, v))
        keyed.sort(key=lambda t: (t[0], t[1]))
        rows[r] = [v for _, v in keyed]

    for _ in range(sweeps):
        before = [list(r) for r in rows]
        for r in range(1, len(rows)):
            _sweep(r, -1)          # down sweep: order by row above
        for r in range(len(rows) - 2, -1, -1):
            _sweep(r, +1)          # up sweep: order by row below
        if rows == before:
            break
    return rows
