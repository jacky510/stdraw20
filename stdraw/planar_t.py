# -*- coding: utf-8 -*-
"""planarT candidate family -- planar-embedding candidates for the
n>10 portfolio (registries #19/#20).

Chain: nx planarity -> combinatorial embedding (all outer-face trials)
-> Tutte straight-line construction -> non-degeneracy gate -> scale to
the card canvas -> portfolio finalist (AS GENERATED, never
re-searched; strict adoption, ties keep layered).

Caliber notes carried over from the w0 night-shift probes:

- Zero-crossing counting MUST be preceded by a non-degeneracy gate:
  cut-vertex / disconnected graphs collapse the uniform barycentric
  system onto shared points and near-zero-length edges never test as
  crossings (registry #20 correction of the #19 stage-1 caliber).
- Plane layer vs card layer are kept separate: plane qualification
  uses numerical-collapse thresholds only (MIN_PAIR_PLANE); card press
  risk is recorded for the comparison, never disqualifies a zero.
- Twin vertices (two non-adjacent vertices with identical neighbor
  sets, e.g. climate perma/ocean) have coincident uniform-barycenter
  solutions for ANY outer polygon -- outer-ring jitter cannot break
  them.  The cure is the sep_twins micro-separation: plane-ness is an
  open property, so small perpendicular moves of a collapsed pair keep
  a plane drawing plane (re-verified by crossing count).
- Engine-chosen anchors (anchors=null caliber) beat geometrically
  inferred anchors: the delivery chain snaps and routes on its own
  (registry #20 1b-a); therefore this family only produces positions.
- Everything is deterministic: crc32-seeded perturbations, fixed
  iteration orders.
"""
import math
import zlib

import networkx as nx
import numpy as np

MIN_PAIR_PLANE = 0.02   # unit-circle scale: numerical collapse only
MIN_EDGE_PLANE = 1e-3
MIN_SPREAD_PLANE = 0.5
SEP_EPS = 0.15          # twin micro-separation amplitude (unit scale)


def _enumerate_faces(emb):
    """All faces of a PlanarEmbed as vertex walks (outer-loop order)."""
    marked = set()
    faces = []
    tf = getattr(emb, "traverse_face", None) or getattr(emb,
                                                        "traversal_face")
    for u in emb:
        for v in emb.neighbors(u):
            if (u, v) in marked:
                continue
            faces.append(list(tf(u, v, marked)))
    return faces


def _tutte(G, outer, jitter_seed=None, weight_seed=None, sep_twins=False):
    """Tutte straight-line embedding with `outer` fixed on a convex
    polygon; inner vertices = weighted barycenter of neighbors.  See
    module docstring for the jitter/weight/sep_twins calibers."""
    k = len(outer)
    pos = {}
    for i, v in enumerate(outer):
        ang = 2.0 * math.pi * i / k
        if jitter_seed is not None:
            h = zlib.crc32(("%s|%s" % (jitter_seed, v)).encode())
            ang += ((h % 2000) / 2000.0 - 0.5) * 0.35
        pos[v] = (math.cos(ang), math.sin(ang))
    outer_set = set(outer)
    inner = [v for v in G if v not in outer_set]
    idx = {v: i for i, v in enumerate(inner)}
    n = len(inner)
    if n == 0:
        return pos, True

    def w(a, b):
        if weight_seed is None:
            return 1.0
        key = "|".join(sorted((a, b)))
        h = zlib.crc32(("%s|%s" % (weight_seed, key)).encode())
        return 1.0 + ((h % 400) / 400.0) * 0.4

    A = np.zeros((n, n))
    bx = np.zeros(n)
    by = np.zeros(n)
    for v in inner:
        i = idx[v]
        nb = list(G[v])
        A[i, i] = float(sum(w(v, u) for u in nb))
        for u in nb:
            if u in idx:
                A[i, idx[u]] = -w(v, u)
            else:
                bx[i] += w(v, u) * pos[u][0]
                by[i] += w(v, u) * pos[u][1]
    det = np.linalg.det(A) if n <= 60 else 1.0
    try:
        xs = np.linalg.solve(A, bx)
        ys = np.linalg.solve(A, by)
    except np.linalg.LinAlgError:
        return pos, False
    for v in inner:
        pos[v] = (float(xs[idx[v]]), float(ys[idx[v]]))
    if sep_twins:
        pl = list(pos.items())
        for a in range(len(pl)):
            for b in range(a + 1, len(pl)):
                (va, pa), (vb, pb) = pl[a], pl[b]
                if math.hypot(pa[0] - pb[0], pa[1] - pb[1]) >= MIN_PAIR_PLANE:
                    continue
                mid = ((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2)
                na = [pos[u] for u in G[va] if u in pos]
                nbv = [pos[u] for u in G[vb] if u in pos]
                if na and nbv:
                    ca = (sum(q[0] for q in na) / len(na),
                          sum(q[1] for q in na) / len(na))
                    cb = (sum(q[0] for q in nbv) / len(nbv),
                          sum(q[1] for q in nbv) / len(nbv))
                    dvec = (ca[0] - cb[0], ca[1] - cb[1])
                else:
                    dvec = (1.0, 0.0)
                ln = math.hypot(*dvec)
                if ln < 1e-9:
                    # twins share their neighbors -> identical centroids;
                    # fall back to a fixed vertical split direction
                    dvec = (0.0, 1.0)
                    ln = 1.0
                px, py = -dvec[1] / ln, dvec[0] / ln
                pos[va] = (mid[0] + px * SEP_EPS, mid[1] + py * SEP_EPS)
                pos[vb] = (mid[0] - px * SEP_EPS, mid[1] - py * SEP_EPS)
    return pos, bool(abs(det) > 1e-12)


def _cross(o, a, b):
    return ((a[0] - o[0]) * (b[1] - o[1])
            - (a[1] - o[1]) * (b[0] - o[0]))


def _seg_cross(p1, p2, p3, p4):
    d1, d2 = _cross(p3, p4, p1), _cross(p3, p4, p2)
    d3, d4 = _cross(p1, p2, p3), _cross(p1, p2, p4)
    if ((d1 > 1e-9 and d2 < -1e-9) or (d1 < -1e-9 and d2 > 1e-9)) \
            and ((d3 > 1e-9 and d4 < -1e-9) or (d3 < -1e-9 and d4 > 1e-9)):
        return True
    if abs(d1) < 1e-9 and abs(d2) < 1e-9 and abs(d3) < 1e-9 \
            and abs(d4) < 1e-9:
        xs1, xe1 = sorted((p1[0], p2[0]))
        xs2, xe2 = sorted((p3[0], p4[0]))
        ys1, ye1 = sorted((p1[1], p2[1]))
        ys2, ye2 = sorted((p3[1], p4[1]))
        if max(xs1, xs2) <= min(xe1, xe2) + 1e-9 and \
                max(ys1, ys2) <= min(ye1, ye2) + 1e-9:
            return True
    return False


def _count_crossings(edges, pos):
    segs = [(pos[a], pos[b]) for (a, b) in edges]
    total = 0
    for i in range(len(segs)):
        for j in range(i + 1, len(segs)):
            if len(set(segs[i] + segs[j])) < 4:
                continue
            if _seg_cross(segs[i][0], segs[i][1],
                          segs[j][0], segs[j][1]):
                total += 1
    return total


def _minpair(pos):
    pl = list(pos.values())
    return min(math.hypot(pl[a][0] - pl[b][0], pl[a][1] - pl[b][1])
               for a in range(len(pl)) for b in range(a + 1, len(pl)))


def _nondegenerate(pos, edges):
    pts = list(pos.values())
    if max(p[0] for p in pts) - min(p[0] for p in pts) + \
            max(p[1] for p in pts) - min(p[1] for p in pts) < MIN_SPREAD_PLANE:
        return False
    for a, b in edges:
        if math.hypot(pos[a][0] - pos[b][0],
                      pos[a][1] - pos[b][1]) < MIN_EDGE_PLANE:
            return False
    return _minpair(pos) >= MIN_PAIR_PLANE


def _best_zero_trial(G, edges, emb):
    """Widest non-degenerate geometric-zero trial, or None.  Rescue
    chain per trial: uniform -> outer-ring jitter -> asymmetric
    weights -> twin micro-separation (each plane-verified)."""
    best = None
    faces = [f for f in _enumerate_faces(emb) if len(f) >= 3]
    for fi, face in enumerate(faces):
        pos, sol = _tutte(G, face)
        if not sol:
            continue
        mp = _minpair(pos)
        if mp < MIN_PAIR_PLANE:
            for sd in ("%d-a" % fi, "%d-b" % fi, "%d-c" % fi):
                pj, sj = _tutte(G, face, jitter_seed=sd)
                if sj:
                    mjp = _minpair(pj)
                    if mjp > mp:
                        pos, mp = pj, mjp
        if mp < MIN_PAIR_PLANE:
            for sd in ("%d-A" % fi, "%d-B" % fi, "%d-C" % fi):
                pw, sw = _tutte(G, face, jitter_seed=sd, weight_seed=sd)
                if sw and _minpair(pw) > mp and \
                        _count_crossings(edges, pw) == 0:
                    pos, mp = pw, _minpair(pw)
                    break
        if mp < MIN_PAIR_PLANE:
            ps, ss = _tutte(G, face, sep_twins=True)
            if ss:
                mps = _minpair(ps)
                if mps >= MIN_PAIR_PLANE and \
                        _count_crossings(edges, ps) == 0:
                    pos, mp = ps, mps
        if mp < MIN_PAIR_PLANE or not _nondegenerate(pos, edges):
            continue
        if _count_crossings(edges, pos) == 0 and \
                (best is None or mp > best[2]):
            best = (face, pos, mp)
    return best


def _board_blocks(G):
    """Block-cut tree: (blocks, root, parent map block->(parent, cut))."""
    bcs = [frozenset(b) for b in nx.biconnected_components(G)]
    if not bcs:
        return [], None, {}
    cuts = set(nx.articulation_points(G))
    root = max(bcs, key=len)
    parent = {root: None}
    from collections import deque
    q = deque([root])
    placed = {root}
    while q:
        B = q.popleft()
        for cv in cuts & B:
            for other in bcs:
                if other in placed:
                    continue
                if cv in other:
                    parent[other] = (B, cv)
                    placed.add(other)
                    q.append(other)
    for b in bcs:
        if b not in parent:
            parent[b] = None  # disconnected component root
    return bcs, root, parent


def _solve_block(G_sub, seed="b"):
    """Independent Tutte for a ring block (twin-retry with jitter)."""
    ok, emb = nx.check_planarity(G_sub)
    if not ok:
        return None, None, False
    faces = [f for f in _enumerate_faces(emb) if len(f) >= 3]
    for fi, face in enumerate(faces):
        pos, sol = _tutte(G_sub, face)
        if not sol:
            continue
        if _minpair(pos) < MIN_PAIR_PLANE:
            best = (pos, _minpair(pos))
            for sd in ("%s-%d-a" % (seed, fi), "%s-%d-b" % (seed, fi),
                       "%s-%d-c" % (seed, fi)):
                pj, sj = _tutte(G_sub, face, jitter_seed=sd)
                if sj and _minpair(pj) > best[1]:
                    best = (pj, _minpair(pj))
            pos = best[0]
        return pos, face, True
    return None, None, False


def _assemble(G, E, tree, root, overrides=None):
    """Radial block assembly (see registry #20): children unfold
    outward from each cut vertex in spread sectors."""
    overrides = overrides or {}
    pos = {}
    rnodes = sorted(root)
    G_root = G.subgraph(rnodes).copy()
    if len(rnodes) == 2:
        bpos = {rnodes[0]: (0.0, 0.0), rnodes[1]: (1.0, 0.0)}
    else:
        bpos, _o, ok = _solve_block(G_root, seed="root")
        if not ok:
            return None
    for v, p in bpos.items():
        pos[v] = p
    from collections import deque
    q = deque([root])
    bsol = {}
    while q:
        B = q.popleft()
        bn = list(B)
        children = [c for c, ent in tree.items()
                    if isinstance(ent, tuple) and ent[0] == B]
        if not children:
            continue
        by_cut = {}
        for c in children:
            _, cv = tree[c]
            by_cut.setdefault(cv, []).append(c)
        for cv, kids in by_cut.items():
            p_cv = pos[cv]
            if len(bn) == 2:
                ctr = ((pos[bn[0]][0] + pos[bn[1]][0]) / 2,
                       (pos[bn[0]][1] + pos[bn[1]][1]) / 2)
            else:
                ctr = (sum(pos[v][0] for v in bn) / len(bn),
                       sum(pos[v][1] for v in bn) / len(bn))
            base_ang = math.atan2(p_cv[1] - ctr[1], p_cv[0] - ctr[0])
            k = len(kids)
            for i, child in enumerate(kids):
                ang = base_ang + (i - (k - 1) / 2) * \
                    (2 * math.pi / max(k, 1)) * 1.25 \
                    + overrides.get(child, 0.0)
                dirv = (math.cos(ang), math.sin(ang))
                cn = sorted(child)
                G_ch = G.subgraph(cn).copy()
                if len(cn) == 2:
                    other = cn[0] if cn[1] == cv else cn[1]
                    pos[other] = (p_cv[0] + dirv[0] * 1.0,
                                  p_cv[1] + dirv[1] * 1.0)
                    q.append(child)
                    continue
                if child not in bsol:
                    cpos, outer_c, ok = _solve_block(
                        G_ch, seed="%s" % sorted(child)[:2])
                    bsol[child] = (cpos, outer_c)
                    if not ok:
                        return None
                cpos, outer_c = bsol[child]
                if cv not in cpos:
                    return None
                cb = cpos[cv]
                ring_ctr = (sum(cpos[v][0] for v in outer_c) / len(outer_c),
                            sum(cpos[v][1] for v in outer_c) / len(outer_c))
                v0 = (cb[0] - ring_ctr[0], cb[1] - ring_ctr[1])
                a0 = math.atan2(v0[1], v0[0])
                da = math.atan2(dirv[1], dirv[0]) - a0
                ca, sa = math.cos(da), math.sin(da)
                for v in cn:
                    qx, qy = cpos[v]
                    rx = (qx - cb[0]) * ca - (qy - cb[1]) * sa
                    ry = (qx - cb[0]) * sa + (qy - cb[1]) * ca
                    pos[v] = (p_cv[0] + rx, p_cv[1] + ry)
                q.append(child)
    return pos


def _assemble_scan(G, E, tree, root, rounds=4, step=math.pi / 24,
                   span=24):
    """Greedy placement-angle scan over a fixed grid (deterministic):
    while crossings remain, try rotating each child block; keep the
    first angle on the grid that reduces the global crossing count."""
    pos = _assemble(G, E, tree, root)
    if pos is None:
        return None
    c = _count_crossings(E, pos)
    if c == 0:
        return pos
    order = [b for b in tree if isinstance(tree[b], tuple)]
    ov = {}
    for _ in range(rounds):
        improved = False
        for child in order:
            if _count_crossings(E, pos) == 0:
                return pos
            best_d, best_c = None, _count_crossings(E, pos)
            for kk in range(-span, span + 1):
                if kk == 0:
                    continue
                d = kk * step
                ov2 = dict(ov)
                ov2[child] = d
                p2 = _assemble(G, E, tree, root, ov2)
                if p2 is None:
                    continue
                c2 = _count_crossings(E, p2)
                if c2 < best_c:
                    best_c, best_d = c2, d
                    break  # first improvement on the grid
            if best_d is not None:
                ov[child] = ov[child] + best_d if child in ov else best_d
                pos = _assemble(G, E, tree, root, ov)
                improved = True
        if not improved:
            break
    return pos


def generate_candidate(nodes, edges, widths, card_h, cfg):
    """planarT candidate positions for one board, or None.

    nodes: list of node ids; edges: list of (a, b) structural pairs
    (loops excluded by the caller); widths/card_h: card dimensions.
    Returns (pos, y) screen-coordinate dicts (y grows downward), or
    None when the graph is non-planar or no non-degenerate zero-
    crossing straight embedding was found."""
    simple = sorted({tuple(sorted(e)) for e in edges if e[0] != e[1]})
    if not simple:
        return None
    G = nx.Graph()
    G.add_nodes_from(nodes)
    G.add_edges_from(simple)
    ok, emb = nx.check_planarity(G)
    if not ok:
        return None
    hit = _best_zero_trial(G, simple, emb)
    if hit is not None:
        pos = hit[1]
    else:
        # block-assembly fallback (cut-vertex / disconnected boards)
        bcs, root, parent = _board_blocks(G)
        if root is None:
            return None
        pos = _assemble_scan(G, simple, parent, root)
        if pos is None or _count_crossings(simple, pos) != 0 or \
                not _nondegenerate(pos, simple):
            return None
    # scale to the card canvas: min edge -> card-width-aware target,
    # center, flip y to screen coordinates (y grows downward)
    target = max(float(cfg.pitch), max(widths.values()) +
                 float(cfg.min_gap))
    min_e = min(math.hypot(pos[a][0] - pos[b][0],
                           pos[a][1] - pos[b][1]) for a, b in simple)
    s = (target / min_e) if min_e > 1e-12 else 1.0
    xs0 = [pos[v][0] for v in nodes]
    ys0 = [pos[v][1] for v in nodes]
    cx = sum(xs0) / len(xs0)
    cy = sum(ys0) / len(ys0)
    # FHD canvas adaptation (check 8): keep the estimated span within
    # the 0.85 rendering-scale band; uniform shrink preserves the
    # embedding topology, the comparison gate guards press regressions.
    span_x = (max(xs0) - min(xs0)) * s + 240
    span_y = (max(ys0) - min(ys0)) * s + 180
    fhd_cap = 1300.0
    shrink = max(span_x, span_y) / fhd_cap
    if shrink > 1.0:
        s /= shrink
    screen = {v: ((pos[v][0] - cx) * s + 120.0,
                  (cy - pos[v][1]) * s + 90.0) for v in nodes}
    # grid quantization: box LEFT edges onto the 24px column grid (the
    # snap24 best-gate caliber measures the left edge x % 24 -- centers
    # would not do with per-card widths), y onto the 2px even grid
    # (check 6b).  Verified on the w0 probes: uniform shrink + left-edge
    # quantization kept the embedding crossing-free on climate / credit
    # / bullwhip; the comparison gate guards press regressions elsewhere.
    for v in nodes:
        px, py = screen[v]
        lx = round((px - widths[v] / 2.0) / 24.0) * 24.0 + widths[v] / 2.0
        screen[v] = (lx, float(round(py / 2.0)) * 2.0)
    # edge-free cards park outside the embedding bbox (right column)
    deg0 = [v for v in nodes if not any(v in e for e in edges)]
    if deg0:
        mx = max(p[0] for p in screen.values())
        for i, v in enumerate(deg0):
            screen[v] = (mx + 220.0, 130.0 + i * (card_h + 48.0))
    return ({v: screen[v][0] for v in nodes},
            {v: screen[v][1] for v in nodes})
