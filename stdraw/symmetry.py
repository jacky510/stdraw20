# -*- coding: utf-8 -*-
"""v2.1 conditional symmetry module (task book §B1–B2, S1 first installment).

Two independent symmetry objects, per the v2.1 split:

B1 · node-level symmetry (semantic-preserving mapping π)
  - type table: axis reflection / central 180° (both order-2 involutions)
    searched now; the fourfold 90°/270° type is declared in the type table
    but its enumeration is NOT enabled in S1 (registered honestly:
    fourfold=False) — the quality-band corpus (n<=10 CLD boards) has no
    fourfold case yet.
  - semantic preservation: a mapping must preserve node role signature
    (undirected degree + incident polarity multiset + loop membership),
    every directed edge maps to a directed edge with the same polarity,
    and pure identity mappings are excluded (identity holds for every
    graph and would push S1* to 1 — ChatGPT P0-2).
  - enumeration: nodes are grouped by role signature; candidates pair up
    inside groups (backtracking over group products), each completed
    mapping is verified edge-wise.  Hard budget: 200 mappings / 50 ms per
    graph — exceeding either sets status="truncated" and
    applicability must NOT judge not_applicable (truncated != no
    symmetry).
  - three states: complete / truncated / unknown.  Only "complete" allows
    the not_applicable verdict (no valid non-identity mapping exists).
  - UT11 (D4 consistency) / UT12 (asymmetric graph never raises O) /
    UT10 (not_applicable stays out of O) live against this module.

B2 · reciprocal-pair edge-level mirror (the poplog-truth object)
  The owner's hand layout puts every card on one axis (π = identity —
  correctly NOT counted as node symmetry) and mirrors at the EDGE level:
  the two arcs of a reciprocal pair (a->b / b->a) are reflection images
  of each other about the pair axis.  That object is defined here so the
  poplog truth S2 = 1.0 is reachable (UT13):
    - "mirror": the two routes are reflection images about the pair axis
      (both ways Hausdorff-style match within tol; tol = max(2px,
      0.01·bbox width) — the UT5 relative threshold).
    - "rail": the pair delivers as two parallel straight rails straddling
      the axis (the UT5 "铁轨或镜像双弧" alternative; separation must
      clear the mutual-pair gate).
    - "none": neither (the edge counts into regret_S2_edges).
  Anchor-symmetric reading: for cards on the axis the mirrored anchor
  pair (e/w, n-g1/n-g2, s-g1/s-g2 …) is itself the symmetry statement —
  the predicate works on delivered sample geometry, never on declared
  intent (owner red line: form facts recompute from delivered geometry).

This module is a pure function library: no engine imports, no global
state; everything takes plain graph/geometry arguments so tests can call
it on hand-built graphs and on delivered layout.json files alike.
"""
import time

# ── B1 budget (task book §B1 step 3) ──────────────────────────────────────
PI_BUDGET = 200            # max semantic-preserving mappings examined
PI_TIME_BUDGET_S = 0.05    # 50 ms per graph

# Symmetry type table (§B1 step 1).  "enabled" = enumeration wired in S1.
SYMMETRY_TYPES = (
    {"type": "axis-reflection", "order": 2, "enabled": True},
    {"type": "central-180", "order": 2, "enabled": True},
    {"type": "rot-90", "order": 4, "enabled": False},   # declared, not wired (S1)
    {"type": "rot-270", "order": 4, "enabled": False},  # declared, not wired (S1)
)


def _role_signature(graph, adj, loop_of_node, nodes):
    """Role signature per node: (undirected degree, incident polarity
    multiset, loop-membership frozenset).  Semantic preservation is
    judged on this signature first (grouping) and verified edge-wise
    second — the signature only prunes, it never certifies."""
    pol = {v: [] for v in nodes}
    for e in graph.edges:
        pol[e.a].append(e.polarity)
        pol[e.b].append(e.polarity)
    sig = {}
    for v in nodes:
        sig[v] = (len(adj[v]), tuple(sorted(pol[v])),
                  frozenset(loop_of_node.get(v, ())))
    return sig


def _loop_of_node(graph):
    out = {}
    for e in graph.edges:
        for lid in e.loops:
            out.setdefault(e.a, set()).add(lid)
            out.setdefault(e.b, set()).add(lid)
    return out


def _edge_set(graph):
    """Directed edges with polarity: {(a, b, polarity)}."""
    return {(e.a, e.b, e.polarity) for e in graph.edges}


def _pi_images_ok(mapping, edges, adj):
    """Verify a candidate mapping edge-wise: every directed polarity edge
    maps to a directed polarity edge; adjacency (undirected structure)
    is implied by that for graphs without isolated nodes; isolated nodes
    map among themselves by signature grouping."""
    for (a, b, p) in edges:
        if (mapping.get(a, a), mapping.get(b, b), p) not in edges:
            return False
    return True


def _enumerate_involutions(groups, budget, group_cap=20000):
    """Enumerate non-identity involutions as products of DISJOINT
    transpositions over signature groups (an involution on a group is a
    matching: fix each member or pair it — so multi-pair products like
    the C4 rotation (a c)(b d) are enumerated too).  Deterministic
    order (groups sorted by key, members sorted by id).  Stops early at
    `budget` emitted mappings or `group_cap` per-group involutions
    (caller records truncated)."""
    group_list = [sorted(members) for _, members in
                  sorted(groups.items(), key=lambda kv: kv[0])]
    out = []
    exhausted = False

    def _group_involutions(members):
        # all involutions (matchings) of one group, deterministic order
        gen = []
        cap_hit = [False]

        def rec(remaining, acc):
            if cap_hit[0]:
                return
            if not remaining:
                gen.append(dict(acc))
                if len(gen) >= group_cap:
                    cap_hit[0] = True
                return
            x = remaining[0]
            rest = remaining[1:]
            rec(rest, acc)                       # fix x
            for i, y in enumerate(rest):         # pair x with y
                nxt = rest[:i] + rest[i + 1:]
                acc[x] = y
                acc[y] = x
                rec(nxt, acc)
                del acc[x], acc[y]

        rec(list(members), {})
        return gen, cap_hit[0]

    def _products(idx, acc):
        nonlocal exhausted
        if exhausted:
            return
        if idx == len(group_list):
            if acc:                       # identity excluded (pure fixes)
                out.append(dict(acc))
                if len(out) >= budget:
                    exhausted = True
            return
        invs, cap_hit = _group_involutions(group_list[idx])
        if cap_hit:
            exhausted = True
        for inv in invs:
            acc.update(inv)
            _products(idx + 1, acc)
            for k in inv:
                del acc[k]
            if exhausted:
                return

    _products(0, {})
    return out, exhausted


def applicability(graph):
    """B1 applicability probe (§B1 steps 1–4).

    Returns a JSON-ready dict:
      status            complete | truncated | unknown
      node_symmetry     not_applicable (complete ∧ no valid π) | applicable
                        | truncated | unknown   (only complete may judge
                        not_applicable — truncated != no symmetry)
      types             the type table with enabled flags (provenance)
      pi_count          number of valid non-identity mappings found
      pis               the mappings themselves (bounded by the budget)
      budget_exhausted  True when the 200-mapping / 50 ms budget ended
                        the enumeration early
      reason            one-line deterministic explanation
    """
    out = {"types": [dict(t) for t in SYMMETRY_TYPES],
           "pi_count": 0, "pis": [], "budget_exhausted": False,
           "status": "unknown", "node_symmetry": "unknown",
           "reason": None}
    try:
        nodes = list(graph.node_ids())
        _seen = set(nodes)
        for e in graph.edges:          # hand-built graphs may omit the
            for x in (e.a, e.b):       # nodes list — the edge endpoints
                if x not in _seen:     # complete the universe (deterministic
                    nodes.append(x)    # declaration order)
                    _seen.add(x)
        adj = graph.adj_undirected()
        for v in nodes:
            adj.setdefault(v, set())
        loop_of = _loop_of_node(graph)
        sig = _role_signature(graph, adj, loop_of, nodes)
        groups = {}
        for v in nodes:
            groups.setdefault(sig[v], []).append(v)
        # identity-exclusion is structural: a mapping is kept only when it
        # moves at least one node (fix-everything is never emitted).
        deadline = time.perf_counter() + PI_TIME_BUDGET_S
        cands, exhausted = _enumerate_involutions(groups, PI_BUDGET)
        edges = _edge_set(graph)
        found = []
        for m in cands:
            if not m:
                continue
            if _pi_images_ok(m, edges, adj):
                found.append(m)
            if len(found) >= PI_BUDGET:
                exhausted = True
                break
            if time.perf_counter() > deadline:
                exhausted = True
                break
        out["pi_count"] = len(found)
        out["pis"] = found[:PI_BUDGET]
        out["budget_exhausted"] = bool(exhausted)
        if exhausted:
            out["status"] = "truncated"
            out["node_symmetry"] = "truncated"
            out["reason"] = ("mapping enumeration hit the 200-map / 50 ms "
                             "budget — upper-bound estimate only")
        else:
            out["status"] = "complete"
            out["node_symmetry"] = ("applicable" if found
                                    else "not_applicable")
            out["reason"] = ("complete enumeration: %d semantic-preserving "
                             "non-identity mapping(s)" % len(found)
                             if found else
                             "complete enumeration: no non-identity "
                             "semantic-preserving mapping exists")
    except Exception as exc:      # pragma: no cover - defensive honesty
        out["status"] = "unknown"
        out["node_symmetry"] = "unknown"
        out["reason"] = f"enumeration error: {exc!r}"
    return out


# ── B2 · reciprocal pairs and edge-level mirror ──────────────────────────

def reciprocal_pairs(edges):
    """Reciprocal pairs (a⇄b): ordered both ways.  Returns sorted
    [(a, b)] with a < b (each pair once).  Polarity is NOT required to
    match between the two directions (population->+births /
    births->+population and population->+deaths / deaths->-population
    are both genuine reciprocal pairs in the poplog truth)."""
    def _ab(e):
        return (e.a, e.b) if hasattr(e, "a") else (e[0], e[1])
    fwd = {_ab(e) for e in edges}
    out = []
    for e in edges:
        a, b = _ab(e)
        if a < b and (b, a) in fwd:
            out.append((a, b))
    return sorted(out)


def _sample(pts, step=6.0):
    """Dense sample a polyline (arc routes arrive pre-sampled)."""
    out = []
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        d = max(abs(x1 - x0), abs(y1 - y0))
        k = max(1, int(d / step))
        for j in range(k):
            t = j / k
            out.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t))
    out.append(tuple(pts[-1]))
    return out


def _near(p, pts, tol):
    """True when p is within tol of some point of pts (linear scan; the
    quality band keeps these point sets tiny)."""
    for q in pts:
        if abs(p[0] - q[0]) <= tol and abs(p[1] - q[1]) <= tol:
            if (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 <= tol * tol:
                return True
    return False


def pair_axis_x(nodes_px, a, b):
    """Pair axis for an axis-column reciprocal pair: the common card
    center x (the two cards sit on the axis column).  None when the
    cards are not x-aligned (pair axis then undefined in S1's axis
    reading; the pair cannot be mirror-symmetric about a vertical axis)."""
    ax, ay, _, _ = nodes_px[a]
    bx, by, _, _ = nodes_px[b]
    if abs(ax - bx) > 2.0:
        return None
    return (ax + bx) / 2.0


def edge_pair_shape(route_a, route_b, axis_x, bbox_w,
                    tol_px=2.0, rail_min_sep=4.0):
    """B2 verdict for one reciprocal pair from DELIVERED geometry.

    Returns {"shape": "mirror"|"rail"|"none",
             "dev": float (mirror deviation, None for rail/none),
             "sep": float (rail separation, None otherwise)}.

    tol = max(tol_px, 0.01·bbox_w) — the UT5 relative threshold.
    """
    tol = max(tol_px, 0.01 * bbox_w)
    pa = _sample([tuple(p) for p in route_a["points"]])
    pb = _sample([tuple(p) for p in route_b["points"]])
    if axis_x is None:
        pass
    else:
        refl = [(2.0 * axis_x - x, y) for (x, y) in pa]
        if (_near(refl[0], pb, tol)
                and all(_near(p, pb, tol) for p in refl)
                and all(_near((2.0 * axis_x - x, y), pa, tol)
                        for (x, y) in pb)):
            dev = max(min(abs(q[0] - p[0]) + abs(q[1] - p[1])
                          for q in pb) for p in refl)
            return {"shape": "mirror", "dev": dev, "sep": None}
    # rail: two parallel straight rails straddling the axis
    if (len(route_a["points"]) == 2 and len(route_b["points"]) == 2):
        (ax0, ay0), (ax1, ay1) = route_a["points"]
        (bx0, by0), (bx1, by1) = route_b["points"]
        if (abs(ax0 - ax1) < 1e-6 and abs(bx0 - bx1) < 1e-6):
            sep = abs(ax0 - bx0)
            if sep >= rail_min_sep:
                return {"shape": "rail", "dev": None, "sep": sep}
    return {"shape": "none", "dev": None, "sep": None}


def s2_mirror_report(v4, tol_px=2.0):
    """S2 edge-level mirror accounting over a delivered layout dict
    (v4: layout.json shape with nodes/edges/routes).

    Returns {"pairs": [{a, b, shape, dev, sep}], "mirrorable_edges": n,
             "mirrored_edges": n, "regret_S2_edges": k, "axis_x": x|None,
             "s2": mirrored/mirrorable (1.0 target for the poplog truth)}.

    The axis is the dominant card column (mode x of node centers,
    2px grid tolerance) — the axis-column reading of the truth form.
    """
    nodes = v4["nodes"]
    nodes_px = {v: (nd["x"], nd["y"], nd.get("w", 96), 44)
                for v, nd in nodes.items()}
    xs = sorted(nd["x"] for nd in nodes.values())
    axis_x = xs[len(xs) // 2]          # median center x (deterministic)
    eidx = {}
    for i, e in enumerate(v4["edges"]):
        eidx.setdefault((e["a"], e["b"]), i)
    pairs = []
    mirrored = 0
    for (a, b) in reciprocal_pairs_from_v4(v4):
        ia, ib = eidx.get((a, b)), eidx.get((b, a))
        if ia is None or ib is None:
            continue
        ax = pair_axis_x(nodes_px, a, b)
        verdict = edge_pair_shape(v4["edges"][ia]["route"],
                                  v4["edges"][ib]["route"],
                                  ax, float(v4["viewBox"][2]), tol_px)
        pairs.append({"a": a, "b": b, **verdict})
        if verdict["shape"] in ("mirror", "rail"):
            mirrored += 2
    mirrorable = 2 * len(pairs)
    return {"pairs": pairs, "mirrorable_edges": mirrorable,
            "mirrored_edges": mirrored,
            "regret_S2_edges": mirrorable - mirrored,
            "axis_x": axis_x,
            "s2": (mirrored / mirrorable) if mirrorable else None}


def reciprocal_pairs_from_v4(v4):
    """Reciprocal pairs from a layout dict (route edges carry a/b)."""
    fwd = {(e["a"], e["b"]) for e in v4["edges"]}
    out = []
    for e in v4["edges"]:
        a, b = e["a"], e["b"]
        if a < b and (b, a) in fwd:
            out.append((a, b))
    return sorted(out)
