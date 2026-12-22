# -*- coding: utf-8 -*-
"""Planarization candidate source (stdraw20 M1-A, roadmap v3 section 3).

Port of the upstream stdraw 0.9.0 candidate_planar construction chain --
deletion-set enumeration -> embedding x outer-face enumeration ->
face-constrained drawing -> dual-variant re-insertion -- with three
stdraw20 adaptations:

  D = 0 main line.  Upstream fires only on NON-planar cores ("core already
  planar" is a non-trigger).  stdraw20's dense gap is a GENERATOR gap:
  4 of the 7 dense uncertified corpus graphs have skeleton upper bound 0
  (planar cores -- Stage 1 verdict table).  A planar core is therefore the
  MAIN line here (no deletion, straight embedding drawing), and
  non-planar cores take the deletion chain exactly as upstream.

  Protected edges.  Edges carrying loop tags are protected from deletion
  by default (FAS semantics warning, roadmap section 9.4: feedback loops
  are core CLD semantics, never silently deleted).  relax_protected=True
  exists for graphs whose every deletion set needs a loop edge; it
  records the relaxation honestly in the metadata instead of silently
  widening the search.

  EmbeddingArtifact (roadmap M1-A): every candidate carries
  rotation_system / face_structure / outer_face / skeleton_edges /
  inserted_edges / crossing_points / edge_corridors / generator_id /
  embedding_hash.  The placement is delivered WITH its embedding, not as
  bare coordinates -- bare positions would let the router re-solve every
  edge and lose the insertion order (external review fix 2).

Construction caliber = evaluation caliber: card heights and widths are
INJECTED by the caller (the pipeline's own text metrics), not estimated
here -- the upstream v2 MAJOR-1 lesson (gap-gate elimination of every
construction that guessed the card metrics).

Zero scoring power: the source never reads downstream quality metrics.
Crossing counts of the re-insertion variants are a CONSTRUCTION parameter
prescribed by the chain (computed before any candidate exists in the
pipeline).  Resource rules are preregistered constants (never wall-clock,
never quality): PLANAR_MAX_DELETE / PLANAR_MAX_DELETION_SETS /
PLANAR_MAX_ST_PER_SET.

Determinism: every iteration over sorted structures; integer coordinates
on the 2px grid; no timestamps, no absolute paths.
"""
import hashlib
import json
import math
from collections import defaultdict
from itertools import combinations

from .planar import LayoutConfig, NotPlanarError, PlanarLayout

PLANAR_MAX_DELETE = 2
PLANAR_MAX_DELETION_SETS = 4
PLANAR_MAX_ST_PER_SET = 12
LOOP_WEIGHT_PRIMARY = 2      # kept from upstream: declared-loop edge hits
LOOP_WEIGHT_OTHER = 1        # weigh more than non-loop hits in variant B


class PlanarProbeUnavailable(Exception):
    """Topological non-trigger of the planarization source (honest record,
    not a failure -- the orchestrator convention)."""


# ---- topology probes -------------------------------------------------------

def _core(edges):
    """(nodes, sorted edge tuples) of the core (degree >= 1)."""
    nodes = sorted({v for e in edges for v in e})
    return nodes, sorted(tuple(sorted(e)) for e in edges)


def _is_planar(nodes, edges):
    import networkx as nx
    g = nx.Graph()
    g.add_nodes_from(nodes)
    g.add_edges_from(edges)
    return nx.is_planar(g)


def loop_tagged_edge_set(graph) -> frozenset:
    """Edges (frozensets) carrying at least one declared-loop tag -- the
    default protected set.  graph.edges[i].loops lists the loop ids."""
    out = set()
    for e in graph.edges:
        if getattr(e, "loops", None):
            out.add(frozenset((e.a, e.b)))
    return frozenset(out)


def planar_deletion_sets(edges, protected=frozenset(),
                         max_delete=PLANAR_MAX_DELETE,
                         cap=PLANAR_MAX_DELETION_SETS):
    """All edge subsets (size 1..max_delete) whose removal makes the core
    planar, protected edges excluded, in deterministic (size, index-tuple)
    order, capped by a preregistered resource rule.  Returns
    (list_of_sorted_edge_tuples, capped_flag)."""
    nodes, core_edges = _core(edges)
    if not core_edges:
        return [], False
    deletable = [e for e in core_edges if frozenset(e) not in protected]
    found, capped = [], False
    for size in range(1, max_delete + 1):
        for combo in combinations(deletable, size):
            if len(found) >= cap:
                capped = True
                return found, capped
            kept = [e for e in core_edges if e not in combo]
            if _is_planar(nodes, kept):
                found.append(tuple(sorted(combo)))
    return found, capped


def prune_bridges(edges):
    """Reduce a planar edge list to its cyclic core: iteratively remove
    bridge edges (never part of any cycle) and then degree<2 nodes, to a
    fixpoint.

    Why: the st/visibility machinery assumes biconnectivity-ish structure
    -- euler's face check degenerates on bridges (both half-edges fall in
    ONE face) and Even-Tarjan st-numbering needs cycles through every
    vertex.  Upstream never surfaced this (its probe families are
    3-connected); real corpora have dangling structures.  Removed edges
    come back as honest re-insertion segments (counted in the A/B keys);
    nodes left edgeless fall into the stage3 parking strip like deg0.

    KNOWN LIMITATION (honest boundary): articulation points (two cycles
    sharing one vertex, no bridge) still block st-numbering -- such
    deletion sets emit nothing and the source records fewer candidates.
    Block decomposition is future work, not a silent relaxation.
    """
    import networkx as nx
    alive = sorted({v for e in edges for v in e})
    g = nx.Graph()
    g.add_nodes_from(alive)
    g.add_edges_from(edges)
    changed = True
    while changed:
        changed = False
        for e in list(nx.bridges(g)):
            g.remove_edge(*e)
            changed = True
        deg = {v: g.degree(v) for v in list(g.nodes)}
        drop = [v for v, d in deg.items() if d < 2]
        if drop:
            g.remove_nodes_from(drop)
            changed = True
    kept = sorted(tuple(sorted(e)) for e in g.edges)
    core_nodes = set(g.nodes)
    pruned_edges = [e for e in edges
                    if not (e[0] in core_nodes and e[1] in core_nodes)]
    pruned_nodes = sorted({v for e in pruned_edges for v in e}
                          - core_nodes)
    return kept, pruned_edges, pruned_nodes


# ---- construction-stage re-insertion metrics -------------------------------

def _orient(o, a, b):
    v = (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    return (v > 0) - (v < 0)


def _segments_cross_point(p1, p2, p3, p4):
    """Strict proper crossing (integer-exact) -> intersection point or
    None.  Shared endpoints and collinear overlaps are not crossings."""
    d1, d2 = _orient(p3, p4, p1), _orient(p3, p4, p2)
    d3, d4 = _orient(p1, p2, p3), _orient(p1, p2, p4)
    if not (d1 * d2 < 0 and d3 * d4 < 0):
        return None
    # line-line intersection (denominators nonzero: proper crossing)
    ax, ay = p1
    bx, by = p2
    cx, cy = p3
    dx, dy = p4
    rx, ry = bx - ax, by - ay
    sx, sy = dx - cx, dy - cy
    denom = rx * sy - ry * sx
    t = ((cx - ax) * sy - (cy - ay) * sx) / denom
    return (ax + t * rx, ay + t * ry)


def reinsertion_crossings(positions, all_edges, deleted):
    """Crossings caused by the re-inserted (deleted) edges, drawn as
    straight segments between card centers.  Returns sorted crossing
    descriptors ((edge_a, edge_b, point) with edge_a < edge_b, at least
    one deleted edge per pair; shared-endpoint pairs exempt -- the same
    exemption as the certificate metric).  The point coordinates go into
    the EmbeddingArtifact's crossing_points."""
    deleted_set = {tuple(sorted(e)) for e in deleted}
    segs = {e: (positions[e[0]], positions[e[1]]) for e in all_edges}
    order = sorted(all_edges)
    hits = []
    for i in range(len(order)):
        for j in range(i + 1, len(order)):
            e1, e2 = order[i], order[j]
            if e1 not in deleted_set and e2 not in deleted_set:
                continue
            if set(e1) & set(e2):
                continue                      # shared endpoint exemption
            pt = _segments_cross_point(*segs[e1], *segs[e2])
            if pt is not None:
                hits.append((e1, e2, pt))
    return sorted(hits)


def variant_keys(hits, protected):
    """(A_key, B_cost): A = (count, sorted descriptor tuple) lexicographic;
    B = J_cross = sum of w(c), loop-tagged edges weighing more."""
    a_key = (len(hits), tuple((e1, e2) for e1, e2, _pt in hits))
    j = 0
    for e1, e2, _pt in hits:
        prot = (frozenset(e1) in protected or frozenset(e2) in protected)
        j += LOOP_WEIGHT_PRIMARY if prot else LOOP_WEIGHT_OTHER
    return a_key, j


# ---- artifact --------------------------------------------------------------

def _embedding_hash(rot, kept, deleted):
    payload = json.dumps(
        {"rot": {v: list(rot[v]) for v in sorted(rot)},
         "skeleton": sorted(sorted(e) for e in kept),
         "inserted": sorted(sorted(e) for e in deleted)},
        sort_keys=True, ensure_ascii=True)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]


# ---- source runner ---------------------------------------------------------

def run_planarized(graph, widths, card_h, cfg,
                   max_delete=PLANAR_MAX_DELETE,
                   cap_sets=PLANAR_MAX_DELETION_SETS,
                   st_cap=PLANAR_MAX_ST_PER_SET,
                   relax_protected=False, lc_scale=1.0):
    """Construction core.  Returns a list of candidate dicts of the
    portfolio shape {"pos", "y", "rows", "meta"} (may be empty).  Raises
    PlanarProbeUnavailable for topological non-triggers (honest record).

    widths/card_h/cfg come from the calling pipeline (layout_auto) so the
    construction measures cards exactly like the evaluation does.
    lc_scale inflates the CONSTRUCTION spacing (pitch / card_gap /
    gap_col) — the owner's face-expansion rule at the construction
    caliber: the packing ADAPTS to the larger gaps (a different
    construction, not a scale-invariant post-move), which is what lets
    route exits reach anchor slots the tight packing denied (measured
    on random-n10-i00: ast 2 -> 0 at 1.5 while the same dilation applied
    POST-hoc exploded ast 2 -> 22).
    """
    edges = sorted(tuple(sorted((e.a, e.b))) for e in graph.edges)
    nodes, core_edges = _core(edges)
    if not core_edges:
        raise PlanarProbeUnavailable("no core edges")
    core_planar = _is_planar(nodes, core_edges)

    protected = loop_tagged_edge_set(graph)
    if core_planar:
        sets = [()]                            # D = 0: the main line
        capped_sets = False
    else:
        sets, capped_sets = planar_deletion_sets(core_edges, protected,
                                                 max_delete, cap_sets)
        relaxed = False
        if not sets and relax_protected and protected:
            sets, capped_sets = planar_deletion_sets(
                core_edges, frozenset(), max_delete, cap_sets)
            relaxed = bool(sets)
        if not sets:
            raise PlanarProbeUnavailable(
                "no deletion set of size <= %d restores planarity"
                % max_delete)

    min_gap = getattr(cfg, "min_gap", 16)
    lc = LayoutConfig(card_h=int(card_h),
                      pitch=int((card_h + min_gap) * lc_scale),
                      card_gap=int(min_gap * lc_scale),
                      gap_col=int(min_gap * lc_scale))
    pl = PlanarLayout(graph, lc, card_widths=dict(widths))

    emitted = []
    for di, deleted in enumerate(sets):
        deleted_set = set(deleted)
        kept = [e for e in core_edges if e not in deleted_set]
        # bridge pruning: the st/visibility machinery needs cyclic
        # structure; pruned edges re-insert honestly, pruned nodes park
        kc, pruned_edges, _pruned_nodes = prune_bridges(kept)
        reinsert = sorted(set(deleted) | {tuple(sorted(e))
                                          for e in pruned_edges})
        # the SUBGRAPH embedding is the construction: G-D is planar by
        # selection, G generally is not -- each deletion set probes its
        # own rotation system (a D = 0 set reuses the full graph)
        sub = _SubPl(pl, kc)
        try:
            rot_real = sub.build_rotation()    # artifact: G-D embedding
            rot, dummy = sub.augment(rot_real)
        except (NotPlanarError, AssertionError) as e:
            raise PlanarProbeUnavailable(
                "embedding failed for deletion set %d: %s: %s"
                % (di, type(e).__name__, e)) from e
        best_a = best_b = None                # (key, used, positions, ctx)
        used = 0
        for a, b in sub.edges:
            for s, t in ((a, b), (b, a)):
                if used >= st_cap:
                    break
                st1 = sub._stage1_candidate(rot, s, t)
                if not st1:
                    continue
                try:
                    r = sub._stage2_candidate(rot, dummy, s, t,
                                              st1[0], st1[1], st1[2])
                    v4 = sub.stage3(r[5], r[9], r[7])
                except AssertionError:
                    continue
                used += 1
                pos = {v: (int(n["x"]), int(n["y"]))
                       for v, n in sorted(v4["nodes"].items())}
                hits = reinsertion_crossings(pos, kc + reinsert, reinsert)
                a_key, j = variant_keys(hits, protected)
                if best_a is None or (a_key, used) < (best_a[0], best_a[1]):
                    best_a = (a_key, used, pos, (s, t))
                if best_b is None or (j, a_key, used) < \
                        (best_b[0], best_b[1], best_b[2]):
                    best_b = (j, a_key, used, pos, (s, t))
            if used >= st_cap:
                break
        if best_a is None:
            continue                          # no viable construction
        for variant, pick in (("A", best_a), ("B", best_b)):
            if variant == "A":
                a_key, used_i, pos, st_pair = pick
            else:
                j, a_key, used_i, pos, st_pair = pick
                if used_i == best_a[1]:
                    continue                  # same construction as A
            hits = reinsertion_crossings(pos, kc + reinsert, reinsert)
            a_key, j = variant_keys(hits, protected)
            rows_y = defaultdict(list)
            for v, (x, y) in pos.items():
                rows_y[y].append(v)
            row_list = [sorted(rows_y[yy], key=lambda v: pos[v][0])
                        for yy in sorted(rows_y)]
            meta = {
                "source": "planarized",
                "engine": "planarized-visibility",
                "variant": variant,
                "deleted_edges": [list(e) for e in deleted],
                # reciprocal CLD pairs fold to the same undirected tuple;
                # dedup the provenance list (multiplicity lives in the
                # router's directed pair handling, not here)
                "pruned_bridges": [list(e) for e in sorted(
                    {tuple(sorted(e)) for e in pruned_edges})],
                "deletion_set_index": di,
                "reinsert_crossings": a_key[0],
                "j_cross": j,
                "constructions_enumerated": used,
                "deletion_sets_capped": capped_sets,
                "st_per_set_capped": used >= st_cap,
                "core_planar": core_planar,
                "protected_loop_edges": len(protected),
                "relaxed_loop_protection": bool(
                    relax_protected and deleted_set and protected and
                    any(frozenset(e) in protected for e in deleted)),
                "outer_face_st": list(st_pair),
                # EmbeddingArtifact (roadmap M1-A)
                "embedding_artifact": {
                    "generator_id": "planarized-visibility:v1",
                    "rotation_system": {v: list(rot_real[v])
                                        for v in sorted(rot_real)},
                    "face_structure": [list(f) for f in
                                       _faces_of(rot_real)],
                    "skeleton_edges": sorted(sorted(e) for e in kc),
                    "inserted_edges": sorted(sorted(e) for e in reinsert),
                    "crossing_points": [
                        {"edges": sorted([sorted(e1), sorted(e2)]),
                         "at": [round(px, 1), round(py, 1)]}
                        for e1, e2, (px, py) in hits],
                    "embedding_hash": _embedding_hash(rot_real, kc,
                                                      reinsert),
                },
            }
            emitted.append({
                "pos": {v: pos[v][0] for v in pos},
                "y": {v: pos[v][1] for v in pos},
                "rows": row_list,
                "meta": meta,
            })
        if best_b is not None and best_b[2] == best_a[1]:
            for item in emitted:
                if item["meta"]["deletion_set_index"] == di \
                        and item["meta"]["variant"] == "A":
                    item["meta"]["variant_b_same_construction"] = True
    return emitted


def _faces_of(rot):
    """Face enumeration over a rotation system (planar.PlanarLayout.faces_of
    logic on a plain dict -- no instance needed)."""
    seen = set()
    faces = []
    for u in rot:
        for v in rot[u]:
            if (u, v) in seen:
                continue
            f = []
            cu, cv = u, v
            while (cu, cv) not in seen:
                seen.add((cu, cv))
                f.append(cu)
                nxt = rot[cv][(rot[cv].index(cu) + 1) % len(rot[cv])]
                cu, cv = cv, nxt
            faces.append(f)
    return faces


class _SubPl(PlanarLayout):
    """PlanarLayout over a kept-edge subgraph, reusing the caller's card
    metrics.  The (s,t)/st machinery only ever looks at self.edges, so a
    narrow subclass keeps the injected widths while probing G-D."""

    def __init__(self, base, sub_edges):
        self.cfg = base.cfg
        self.graph = base.graph
        self.id2n = base.id2n
        self.nodes = base.nodes
        self.edges = [tuple(e) for e in sub_edges]
        adj = defaultdict(set)
        for a, b in self.edges:
            adj[a].add(b)
            adj[b].add(a)
        self.deg0 = [n for n in base.nodes if not adj[n]]
        self.core = [n for n in base.nodes if adj[n]]
        self.core_set = set(self.core)
        self.real_adj = adj
        self.card_w = dict(base.card_w)
        self._g = None


def run_fary(graph, widths, card_h, cfg,
             max_delete=PLANAR_MAX_DELETE,
             cap_sets=PLANAR_MAX_DELETION_SETS,
             relax_protected=False, outer_pad=120.0,
             box_clear=1.0, iters=300):
    """Tutte/Fary barycentric straight-line placer - the owner's hand
    method as a construction mode (registry #9 follow-up).

    The owner's drag layouts (i05/i11/i01 graded BEST by replay) are
    straight-line planar drawings: faces sized to the cards, every exit
    a clean straight line, alignment applied only after the crossings
    are gone.  Tutte 1963: pin the outer face's vertices on a convex
    polygon, converge every interior vertex to its neighbors' barycenter
    - the drawing is straight-line crossing-free BY CONSTRUCTION for
    3-connected planar embeddings.  The face-expansion lever is the
    outer polygon's size + the card-box clearance scale.

    Shares run_planarized's deletion-set machinery (non-planar cores
    delete <= PLANAR_MAX_DELETE protected-excluded edges first) and
    bridge pruning; reinsertion crossings score the variants.  Returns
    the portfolio-shape candidate list; raises PlanarProbeUnavailable
    for topological non-triggers.  Deterministic: sorted structures,
    fixed iteration count, no RNG.

    KNOWN LIMITS (honest): Tutte's guarantee needs 3-connectivity -
    folding degeneracies on sparser embeddings are caught by the
    box-clearance scale loop failing (no candidates emitted) and by the
    delivered probes downstream; the owner's alignment pass (Part C) is
    NOT modeled here - the canvases are organic, form gates may fail.
    """
    edges = sorted(tuple(sorted((e.a, e.b))) for e in graph.edges)
    nodes, core_edges = _core(edges)
    if not core_edges:
        raise PlanarProbeUnavailable("no core edges")
    core_planar = _is_planar(nodes, core_edges)

    protected = loop_tagged_edge_set(graph)
    if core_planar:
        sets = [()]
        capped = False
    else:
        sets, capped = planar_deletion_sets(core_edges, protected,
                                            max_delete, cap_sets)
        if not sets and relax_protected and protected:
            sets, capped = planar_deletion_sets(core_edges, frozenset(),
                                                max_delete, cap_sets)
        if not sets:
            raise PlanarProbeUnavailable(
                "no deletion set of size <= %d restores planarity"
                % max_delete)

    min_gap = getattr(cfg, "min_gap", 16)
    lc = LayoutConfig(card_h=int(card_h),
                      pitch=int((card_h + min_gap) * 1.5),
                      card_gap=int(min_gap * 1.5),
                      gap_col=int(min_gap * 1.5))
    pl = PlanarLayout(graph, lc, card_widths=dict(widths))

    emitted = []
    for di, deleted in enumerate(sets):
        deleted_set = set(deleted)
        kept = [e for e in core_edges if e not in deleted_set]
        kc, pruned_edges, _pruned_nodes = prune_bridges(kept)
        reinsert = sorted(set(deleted) | {tuple(sorted(e))
                                          for e in pruned_edges})
        sub = _SubPl(pl, kc)
        try:
            rot_real = sub.build_rotation()
        except (NotPlanarError, AssertionError) as e:
            raise PlanarProbeUnavailable(
                "embedding failed for deletion set %d: %s: %s"
                % (di, type(e).__name__, e)) from e
        rot = {v: list(nbrs) for v, nbrs in rot_real.items()}

        faces = _faces_of(rot)
        if not faces:
            continue
        outer = max(faces, key=len)
        outer_set = list(dict.fromkeys(outer))
        n_out = len(outer_set)
        if n_out < 3:
            continue
        interior = [v for v in sorted(sub.nodes)
                    if v not in outer_set and v in rot]

        # pin the outer face on a padded convex rectangle, in face order
        W = 800.0 + outer_pad
        H = 560.0 + outer_pad
        poly = {}
        per = max(1, (n_out + 3) // 4)
        for i, v in enumerate(outer_set):
            k = i // per
            t = (i % per) / max(1, per)
            if k == 0:
                poly[v] = (outer_pad / 2 + t * W, outer_pad / 2)
            elif k == 1:
                poly[v] = (W + outer_pad / 2, outer_pad / 2 + t * H)
            elif k == 2:
                poly[v] = (W + outer_pad / 2 - t * W, H + outer_pad / 2)
            else:
                poly[v] = (outer_pad / 2, H + outer_pad / 2 - t * H)
        px = {v: poly[v][0] for v in outer_set}
        py = {v: poly[v][1] for v in outer_set}
        init_cx = sum(px.values()) / n_out
        init_cy = sum(py.values()) / n_out
        for i, v in enumerate(sorted(interior)):
            ang = 2 * 3.141592653589793 * i / max(1, len(interior))
            px[v] = init_cx + 60.0 * math.cos(ang)
            py[v] = init_cy + 60.0 * math.sin(ang)

        nbrs = {v: [w for w in rot.get(v, []) if w in px] for v in px}
        for _ in range(iters):
            nx = dict(px)
            ny = dict(py)
            for v in interior:
                ns = nbrs[v]
                if ns:
                    nx[v] = sum(px[w] for w in ns) / len(ns)
                    ny[v] = sum(py[w] for w in ns) / len(ns)
            px, py = nx, ny

        # card-box clearance, two stages (the owner's face-expansion at
        # the construction caliber):
        #   stage 1 - LOCAL pairwise separation: push apart only the box
        #     pairs that overlap, along their connecting vector, by the
        #     overlap amount (bounded sweeps) — a targeted fix that keeps
        #     the drawing card-sized (the global-dilation alternative
        #     blew the canvas up 6x, registry #8 diagnosis);
        #   stage 2 - if local separation cannot converge (the embedding
        #     itself is too tight), fall back to the global scale loop
        #     (the old behavior, honestly kept).
        def boxes_clear_of(bx, by):
            vs = sorted(bx)
            for i in range(len(vs)):
                for j in range(i + 1, len(vs)):
                    a, b = vs[i], vs[j]
                    wa = widths.get(a, 96) / 2 + box_clear * min_gap
                    wb = widths.get(b, 96) / 2 + box_clear * min_gap
                    if abs(bx[a] - bx[b]) < wa + wb and \
                            abs(by[a] - by[b]) < card_h + min_gap:
                        return False
            return True

        def local_separate(bx, by, sweeps=40):
            for _ in range(sweeps):
                vs = sorted(bx)
                moved = False
                for i in range(len(vs)):
                    for j in range(i + 1, len(vs)):
                        a, b = vs[i], vs[j]
                        wa = widths.get(a, 96) / 2 + box_clear * min_gap
                        wb = widths.get(b, 96) / 2 + box_clear * min_gap
                        dx = bx[b] - bx[a]
                        dy = by[b] - by[a]
                        if abs(dx) < wa + wb and abs(dy) < card_h + min_gap:
                            dist = math.hypot(dx, dy) or 1.0
                            need = ((wa + wb) / max(abs(dx) / dist, 1e-9),
                                    (card_h + min_gap) / max(abs(dy) / dist,
                                                             1e-9))
                            push = (max(need) - dist) / 2 + 2.0
                            ux, uy = dx / dist, dy / dist
                            bx[a] -= ux * push
                            by[a] -= uy * push
                            bx[b] += ux * push
                            by[b] += uy * push
                            moved = True
                if not moved:
                    return True
            return False

        _bx0 = {v: px[v] for v in px}
        _by0 = {v: py[v] for v in py}
        _sep_ok = local_separate(_bx0, _by0)
        s = 1.0
        if _sep_ok:
            bx, by = _bx0, _by0
        else:
            for _ in range(60):
                if boxes_clear_of({v: init_cx + (px[v] - init_cx) * s
                                   for v in px},
                                  {v: init_cy + (py[v] - init_cy) * s
                                   for v in py}):
                    break
                s *= 1.15
            _bxg = {v: init_cx + (px[v] - init_cx) * s for v in px}
            _byg = {v: init_cy + (py[v] - init_cy) * s for v in py}
            if not boxes_clear_of(_bxg, _byg):
                continue
            bx, by = _bxg, _byg
        pos = {v: (int(round(bx[v])), int(round(by[v]))) for v in bx}
        # prune_bridges may have dropped degree<2 nodes - park them on a
        # strip above the drawing (stage3's deg0 caliber), so the
        # emitted candidate covers the FULL node set
        _missing = [v for v in sub.nodes if v not in pos]
        if _missing:
            _top = min(by.values()) - card_h - min_gap
            _cur = 40.0
            for v in _missing:
                pos[v] = (int(round(_cur)), int(round(_top)))
                _cur += widths.get(v, 96) + min_gap
            for v in _missing:
                by[v] = pos[v][1]
                bx[v] = pos[v][0]

        hits = reinsertion_crossings(pos, kc + reinsert, reinsert)
        a_key, j = variant_keys(hits, protected)
        rows_y = defaultdict(list)
        for v, (x, yv) in pos.items():
            rows_y[yv].append(v)
        row_list = [sorted(rows_y[yy], key=lambda v: pos[v][0])
                    for yy in sorted(rows_y)]
        meta = {
            "source": "fary",
            "engine": "fary-barycentric",
            "variant": "fary",
            "deleted_edges": [list(e) for e in deleted],
            "pruned_bridges": [list(e) for e in sorted(
                {tuple(sorted(e)) for e in pruned_edges})],
            "deletion_set_index": di,
            "reinsert_crossings": a_key[0],
            "j_cross": j,
            "core_planar": core_planar,
            "box_scale": round(s, 3),
            "outer_face_len": n_out,
            "deletion_sets_capped": capped,
            "embedding_artifact": {
                "generator_id": "fary-barycentric:v1",
                "rotation_system": {v: list(rot_real[v])
                                    for v in sorted(rot_real)},
                "face_structure": [list(f) for f in faces],
                "outer_face": list(outer),
                "skeleton_edges": sorted(sorted(e) for e in kc),
                "inserted_edges": sorted(sorted(e) for e in reinsert),
                "embedding_hash": _embedding_hash(rot_real, kc, reinsert),
            },
        }
        emitted.append({
            "pos": {v: pos[v][0] for v in pos},
            "y": {v: pos[v][1] for v in pos},
            "rows": row_list,
            "meta": meta,
        })
    return emitted


def run_fary_sat(graph, widths, card_h, cfg,
                 max_delete=PLANAR_MAX_DELETE,
                 cap_sets=PLANAR_MAX_DELETION_SETS,
                 relax_protected=False, outer_pad=140.0,
                 box_clear=1.0, iters=300, time_limit=30):
    """CP-SAT constrained barycentric placer — Part B'' (the card-aware
    construction the point-vs-box mismatch diagnosis called for).

    The Tutte barycentric solve guarantees straight-line crossing-free
    drawings for POINTS; the cards are BOXES, and the naive box-clearance
    scaling blows the canvas up (registry #8: the 5000px spread) while
    post-hoc moves break either crossings or anchors (faryB/faryC
    measured).  The right object: THE NEAREST CARD-REALIZABLE DRAWING TO
    THE TUTTE SOLUTION — minimize the L1 position deviation from the
    unconstrained barycentric solve subject to card-box non-overlap
    (2D disjunctive constraints) and the outer-face pinning.  Small
    deviations preserve the planar structure empirically; the delivered
    probes validate (vis/ast recounted on the assembled canvas).

    Shares run_planarized's deletion-set machinery; deterministic
    (num_workers=1, no wall-clock in the objective; time_limit is a
    safety stop, the best solution found so far is used).
    """
    edges = sorted(tuple(sorted((e.a, e.b))) for e in graph.edges)
    nodes, core_edges = _core(edges)
    if not core_edges:
        raise PlanarProbeUnavailable("no core edges")
    core_planar = _is_planar(nodes, core_edges)

    protected = loop_tagged_edge_set(graph)
    if core_planar:
        sets = [()]
        capped = False
    else:
        sets, capped = planar_deletion_sets(core_edges, protected,
                                            max_delete, cap_sets)
        if not sets and relax_protected and protected:
            sets, capped = planar_deletion_sets(core_edges, frozenset(),
                                                max_delete, cap_sets)
        if not sets:
            raise PlanarProbeUnavailable(
                "no deletion set of size <= %d restores planarity"
                % max_delete)

    min_gap = getattr(cfg, "min_gap", 16)
    lc = LayoutConfig(card_h=int(card_h),
                      pitch=int((card_h + min_gap) * 1.5),
                      card_gap=int(min_gap * 1.5),
                      gap_col=int(min_gap * 1.5))
    pl = PlanarLayout(graph, lc, card_widths=dict(widths))

    from ortools.sat.python import cp_model

    emitted = []
    for di, deleted in enumerate(sets):
        deleted_set = set(deleted)
        kept = [e for e in core_edges if e not in deleted_set]
        kc, pruned_edges, _pruned_nodes = prune_bridges(kept)
        reinsert = sorted(set(deleted) | {tuple(sorted(e))
                                          for e in pruned_edges})
        sub = _SubPl(pl, kc)
        try:
            rot_real = sub.build_rotation()
        except (NotPlanarError, AssertionError) as e:
            raise PlanarProbeUnavailable(
                "embedding failed for deletion set %d: %s: %s"
                % (di, type(e).__name__, e)) from e
        rot = {v: list(nbrs) for v, nbrs in rot_real.items()}

        faces = _faces_of(rot)
        if not faces:
            continue
        outer = max(faces, key=len)
        outer_set = list(dict.fromkeys(outer))
        n_out = len(outer_set)
        if n_out < 3:
            continue
        interior = [v for v in sorted(sub.nodes)
                    if v not in outer_set and v in rot]

        # the unconstrained Tutte reference (Jacobi iterations)
        W = 900.0 + outer_pad
        H = 640.0 + outer_pad
        poly = {}
        per = max(1, (n_out + 3) // 4)
        for i, v in enumerate(outer_set):
            k = i // per
            t = (i % per) / max(1, per)
            if k == 0:
                poly[v] = (outer_pad / 2 + t * W, outer_pad / 2)
            elif k == 1:
                poly[v] = (W + outer_pad / 2, outer_pad / 2 + t * H)
            elif k == 2:
                poly[v] = (W + outer_pad / 2 - t * W, H + outer_pad / 2)
            else:
                poly[v] = (outer_pad / 2, H + outer_pad / 2 - t * H)
        px = {v: poly[v][0] for v in outer_set}
        py = {v: poly[v][1] for v in outer_set}
        init_cx = sum(px.values()) / n_out
        init_cy = sum(py.values()) / n_out
        for i, v in enumerate(sorted(interior)):
            ang = 2 * 3.141592653589793 * i / max(1, len(interior))
            px[v] = init_cx + 60.0 * math.cos(ang)
            py[v] = init_cy + 60.0 * math.sin(ang)
        nbrs = {v: [w for w in rot.get(v, []) if w in px] for v in px}
        for _ in range(iters):
            nx = dict(px)
            ny = dict(py)
            for v in interior:
                ns = nbrs[v]
                if ns:
                    nx[v] = sum(px[w] for w in ns) / len(ns)
                    ny[v] = sum(py[w] for w in ns) / len(ns)
            px, py = nx, ny
        # normalize: shift so the drawing sits in positive coordinates
        _minx = min(px.values())
        _miny = min(py.values())
        px = {v: px[v] - _minx + outer_pad / 2 for v in px}
        py = {v: py[v] - _miny + outer_pad / 2 for v in py}

        # CP-SAT: nearest card-realizable drawing to the Tutte reference
        m = cp_model.CpModel()
        all_nodes = sorted(sub.nodes)
        # prune_bridges-dropped nodes have no Tutte reference position -
        # park them above the drawing (the L1 term keeps them there,
        # non-overlap still applies)
        _missing_ref = [v for v in all_nodes if v not in px]
        for i, v in enumerate(_missing_ref):
            px[v] = 60.0 + i * 160.0
            py[v] = 24.0
        xvar = {v: m.NewIntVar(0, 4000, "x_%s" % v) for v in all_nodes}
        yvar = {v: m.NewIntVar(0, 3000, "y_%s" % v) for v in all_nodes}
        dxvar = {v: m.NewIntVar(0, 4000, "dx_%s" % v) for v in all_nodes}
        dyvar = {v: m.NewIntVar(0, 3000, "dy_%s" % v) for v in all_nodes}
        for v in all_nodes:
            m.Add(dxvar[v] >= xvar[v] - int(round(px[v])))
            m.Add(dxvar[v] >= int(round(px[v])) - xvar[v])
            m.Add(dyvar[v] >= yvar[v] - int(round(py[v])))
            m.Add(dyvar[v] >= int(round(py[v])) - yvar[v])
        # pin the outer face on the reference polygon (rounded)
        for v in outer_set:
            m.Add(xvar[v] == int(round(px[v])))
            m.Add(yvar[v] == int(round(py[v])))
        # card-box non-overlap: per pair, x-separated OR y-separated
        vs = sorted(all_nodes)
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                a, b = vs[i], vs[j]
                wa = int(widths.get(a, 96) / 2 + box_clear * min_gap)
                wb = int(widths.get(b, 96) / 2 + box_clear * min_gap)
                hsep = wa + wb
                vsep = int(card_h) + int(min_gap)
                # non-overlap: exactly one of the four separation
                # quadrants (a-left / b-left / a-above / b-above) — the
                # crippled two-literal disjunction (a-left OR a-above)
                # was measured infeasible on 5 pinned pairs (the b-left
                # and b-above configurations were unrepresentable).
                _q = [m.NewBoolVar("q%d_%s_%s" % (qi, a, b))
                      for qi in range(4)]
                m.Add(xvar[a] + hsep <= xvar[b]).OnlyEnforceIf(_q[0])
                m.Add(xvar[b] + hsep <= xvar[a]).OnlyEnforceIf(_q[1])
                m.Add(yvar[a] + vsep <= yvar[b]).OnlyEnforceIf(_q[2])
                m.Add(yvar[b] + vsep <= yvar[a]).OnlyEnforceIf(_q[3])
                m.AddExactlyOne(_q)
        m.Minimize(sum(dxvar.values()) + sum(dyvar.values()))
        solver = cp_model.CpSolver()
        solver.parameters.num_workers = 1        # determinism iron rule
        solver.parameters.max_time_in_seconds = float(time_limit)
        st = solver.Solve(m)
        if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            continue
        pos = {v: (solver.Value(xvar[v]), solver.Value(yvar[v]))
               for v in all_nodes}

        hits = reinsertion_crossings(pos, kc + reinsert, reinsert)
        a_key, j = variant_keys(hits, protected)
        rows_y = defaultdict(list)
        for v, (x, yv) in pos.items():
            rows_y[yv].append(v)
        row_list = [sorted(rows_y[yy], key=lambda v: pos[v][0])
                    for yy in sorted(rows_y)]
        meta = {
            "source": "fary-sat",
            "engine": "fary-sat-barycentric",
            "variant": "fary-sat",
            "deleted_edges": [list(e) for e in deleted],
            "pruned_bridges": [list(e) for e in sorted(
                {tuple(sorted(e)) for e in pruned_edges})],
            "deletion_set_index": di,
            "reinsert_crossings": a_key[0],
            "j_cross": j,
            "core_planar": core_planar,
            "solve_status": solver.StatusName(st),
            "deletion_sets_capped": capped,
            "embedding_artifact": {
                "generator_id": "fary-sat-barycentric:v1",
                "rotation_system": {v: list(rot_real[v])
                                    for v in sorted(rot_real)},
                "face_structure": [list(f) for f in faces],
                "outer_face": list(outer),
                "skeleton_edges": sorted(sorted(e) for e in kc),
                "inserted_edges": sorted(sorted(e) for e in reinsert),
                "embedding_hash": _embedding_hash(rot_real, kc, reinsert),
            },
        }
        emitted.append({
            "pos": {v: pos[v][0] for v in pos},
            "y": {v: pos[v][1] for v in pos},
            "rows": row_list,
            "meta": meta,
        })
    return emitted


def run_fary_grid(graph, widths, card_h, cfg,
                  max_delete=PLANAR_MAX_DELETE,
                  cap_sets=PLANAR_MAX_DELETION_SETS,
                  relax_protected=False, outer_pad=140.0,
                  iters=300, time_limit=30, k=5, spacing=None):
    """Column-band quantized CP-SAT placer — Part C proper (the owner's
    grid form, mechanized).

    The five hand-truth boards share one geometry: a COLUMN x BAND grid
    (columns ~100-160px apart, bands ~98-110px, per-card y stagger),
    all-straight routing, cv 0.07-0.33.  This placer asks CP-SAT for THE
    NEAREST SUCH GRID DRAWING TO THE TUTTE SOLUTION:

      - k column slots (uniform spacing >= widest card + min_gap) and
        uniform-pitch band slots;
      - each node assigned to one (column, band) cell — the grid
        structure makes card non-overlap HOLD BY CONSTRUCTION;
      - the objective minimizes the L1 position deviation from the
        unconstrained Tutte barycentric solve — the nearest grid drawing
        to the crossing-free guarantee.

    The straight-line planarity is NOT theorem-guaranteed under the
    quantization (the delivered probes validate); determinism:
    num_workers=1, fixed k/spacing, no RNG.
    """
    edges = sorted(tuple(sorted((e.a, e.b))) for e in graph.edges)
    nodes, core_edges = _core(edges)
    if not core_edges:
        raise PlanarProbeUnavailable("no core edges")
    core_planar = _is_planar(nodes, core_edges)

    protected = loop_tagged_edge_set(graph)
    if core_planar:
        sets = [()]
        capped = False
    else:
        sets, capped = planar_deletion_sets(core_edges, protected,
                                            max_delete, cap_sets)
        if not sets and relax_protected and protected:
            sets, capped = planar_deletion_sets(core_edges, frozenset(),
                                                max_delete, cap_sets)
        if not sets:
            raise PlanarProbeUnavailable(
                "no deletion set of size <= %d restores planarity"
                % max_delete)

    min_gap = getattr(cfg, "min_gap", 16)
    lc = LayoutConfig(card_h=int(card_h),
                      pitch=int((card_h + min_gap) * 1.5),
                      card_gap=int(min_gap * 1.5),
                      gap_col=int(min_gap * 1.5))
    pl = PlanarLayout(graph, lc, card_widths=dict(widths))

    from ortools.sat.python import cp_model

    emitted = []
    for di, deleted in enumerate(sets):
        deleted_set = set(deleted)
        kept = [e for e in core_edges if e not in deleted_set]
        kc, pruned_edges, _pruned_nodes = prune_bridges(kept)
        reinsert = sorted(set(deleted) | {tuple(sorted(e))
                                          for e in pruned_edges})
        sub = _SubPl(pl, kc)
        try:
            rot_real = sub.build_rotation()
        except (NotPlanarError, AssertionError) as e:
            raise PlanarProbeUnavailable(
                "embedding failed for deletion set %d: %s: %s"
                % (di, type(e).__name__, e)) from e
        rot = {v: list(nbrs) for v, nbrs in rot_real.items()}

        faces = _faces_of(rot)
        if not faces:
            continue
        outer = max(faces, key=len)
        outer_set = list(dict.fromkeys(outer))
        n_out = len(outer_set)
        if n_out < 3:
            continue
        interior = [v for v in sorted(sub.nodes)
                    if v not in outer_set and v in rot]

        # the unconstrained Tutte reference (Jacobi iterations)
        W = 900.0 + outer_pad
        H = 640.0 + outer_pad
        poly = {}
        per = max(1, (n_out + 3) // 4)
        for i, v in enumerate(outer_set):
            kq = i // per
            t = (i % per) / max(1, per)
            if kq == 0:
                poly[v] = (outer_pad / 2 + t * W, outer_pad / 2)
            elif kq == 1:
                poly[v] = (W + outer_pad / 2, outer_pad / 2 + t * H)
            elif kq == 2:
                poly[v] = (W + outer_pad / 2 - t * W, H + outer_pad / 2)
            else:
                poly[v] = (outer_pad / 2, H + outer_pad / 2 - t * H)
        px = {v: poly[v][0] for v in outer_set}
        py = {v: poly[v][1] for v in outer_set}
        init_cx = sum(px.values()) / n_out
        init_cy = sum(py.values()) / n_out
        for i, v in enumerate(sorted(interior)):
            ang = 2 * 3.141592653589793 * i / max(1, len(interior))
            px[v] = init_cx + 60.0 * math.cos(ang)
            py[v] = init_cy + 60.0 * math.sin(ang)
        nbrs = {v: [w for w in rot.get(v, []) if w in px] for v in px}
        for _ in range(iters):
            nx = dict(px)
            ny = dict(py)
            for v in interior:
                ns = nbrs[v]
                if ns:
                    nx[v] = sum(px[w] for w in ns) / len(ns)
                    ny[v] = sum(py[w] for w in ns) / len(ns)
            px, py = nx, ny
        _minx = min(px.values())
        _miny = min(py.values())
        px = {v: px[v] - _minx + outer_pad / 2 for v in px}
        py = {v: py[v] - _miny + outer_pad / 2 for v in py}
        _missing_ref = [v for v in sorted(sub.nodes) if v not in px]
        for i, v in enumerate(_missing_ref):
            px[v] = 60.0 + i * 160.0
            py[v] = 24.0

        # CP-SAT: the nearest (k-column x uniform-pitch-band) grid
        # drawing to the Tutte reference
        m = cp_model.CpModel()
        all_nodes = sorted(sub.nodes)
        _maxw = max(int(widths.get(v, 96)) for v in all_nodes)
        _sp = spacing if spacing else max(cfg.pitch,
                                          _maxw + int(min_gap) * 2)
        nband = max(2, (len(all_nodes) + k - 1) // max(1, k))
        colv = [m.NewIntVar(60, 3400, "col_%d" % i) for i in range(k)]
        for i in range(k - 1):
            m.Add(colv[i + 1] >= colv[i] + _sp)
        bandv = [m.NewIntVar(cfg.top, cfg.top + (nband - 1) * cfg.pitch,
                             "band_%d" % i) for i in range(nband)]
        for i in range(nband - 1):
            m.Add(bandv[i + 1] >= bandv[i] + cfg.pitch)
        xvar = {v: m.NewIntVar(0, 3400, "x_%s" % v) for v in all_nodes}
        yvar = {v: m.NewIntVar(cfg.top, cfg.top + (nband - 1) * cfg.pitch,
                               "y_%s" % v) for v in all_nodes}
        dxvar = {v: m.NewIntVar(0, 4000, "dx_%s" % v) for v in all_nodes}
        dyvar = {v: m.NewIntVar(0, 3000, "dy_%s" % v) for v in all_nodes}
        assign = {}
        for v in all_nodes:
            lits = []
            for si in range(k):
                a = m.NewBoolVar("c%d_%s" % (si, v))
                lits.append(a)
                m.Add(xvar[v] == colv[si]).OnlyEnforceIf(a)
            m.AddExactlyOne(lits)
            blits = []
            for bi in range(nband):
                a = m.NewBoolVar("b%d_%s" % (bi, v))
                blits.append(a)
                m.Add(yvar[v] == bandv[bi]).OnlyEnforceIf(a)
            m.AddExactlyOne(blits)
            assign[v] = (lits, blits)
            m.Add(dxvar[v] >= xvar[v] - int(round(px[v])))
            m.Add(dxvar[v] >= int(round(px[v])) - xvar[v])
            m.Add(dyvar[v] >= yvar[v] - int(round(py[v])))
            m.Add(dyvar[v] >= int(round(py[v])) - yvar[v])
        # same-cell forbiddance: two nodes in one column AND one band
        for i in range(len(all_nodes)):
            for j in range(i + 1, len(all_nodes)):
                a, b = all_nodes[i], all_nodes[j]
                for si in range(k):
                    for bi in range(nband):
                        m.AddBoolOr([
                            assign[a][0][si].Not(),
                            assign[a][1][bi].Not(),
                            assign[b][0][si].Not(),
                            assign[b][1][bi].Not()])
        m.Minimize(sum(dxvar.values()) + sum(dyvar.values()))
        solver = cp_model.CpSolver()
        solver.parameters.num_workers = 1        # determinism iron rule
        solver.parameters.max_time_in_seconds = float(time_limit)
        st = solver.Solve(m)
        if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            continue
        pos = {v: (solver.Value(xvar[v]), solver.Value(yvar[v]))
               for v in all_nodes}

        # local refinement (deterministic): the L1-nearest grid
        # assignment can hold straight-line crossings (the quantization
        # moves cards across the embedding's face structure); the cheap
        # judge (reinsertion_crossings on the point positions -- pure
        # geometry, no routing) drives a bounded card-to-adjacent-cell
        # climb; box-clearance is a hard constraint at every step.
        def _grid_crossings(pp):
            return len(reinsertion_crossings(pp, kc + reinsert, reinsert))

        def _boxes_clear_pp(pp):
            vs2 = sorted(pp)
            for i2 in range(len(vs2)):
                for j2 in range(i2 + 1, len(vs2)):
                    a2, b2 = vs2[i2], vs2[j2]
                    wa2 = widths.get(a2, 96) / 2 + min_gap
                    wb2 = widths.get(b2, 96) / 2 + min_gap
                    if abs(pp[a2][0] - pp[b2][0]) < wa2 + wb2 and                             abs(pp[a2][1] - pp[b2][1]) < card_h + min_gap:
                        return False
            return True

        _cur = {v: (int(pos[v][0]), int(pos[v][1])) for v in pos}
        _cur_x = _grid_crossings(_cur)
        for _sweep in range(3):
            improved = False
            for v in sorted(_cur):
                cx, cy = _cur[v]
                for dxx, dyy in ((-_sp, 0), (_sp, 0), (0, -cfg.pitch),
                                 (0, cfg.pitch)):
                    _cand = dict(_cur)
                    _cand[v] = (cx + dxx, cy + dyy)
                    if not _boxes_clear_pp(_cand):
                        continue
                    _cc = _grid_crossings(_cand)
                    if _cc < _cur_x:
                        _cur = _cand
                        _cur_x = _cc
                        improved = True
            if not improved:
                break
        pos = _cur

        hits = reinsertion_crossings(pos, kc + reinsert, reinsert)
        a_key, j = variant_keys(hits, protected)
        rows_y = defaultdict(list)
        for v, (x, yv) in pos.items():
            rows_y[yv].append(v)
        row_list = [sorted(rows_y[yy], key=lambda v: pos[v][0])
                    for yy in sorted(rows_y)]
        meta = {
            "source": "fary-grid",
            "engine": "fary-grid-barycentric",
            "variant": "fary-grid",
            "deleted_edges": [list(e) for e in deleted],
            "pruned_bridges": [list(e) for e in sorted(
                {tuple(sorted(e)) for e in pruned_edges})],
            "deletion_set_index": di,
            "reinsert_crossings": a_key[0],
            "j_cross": j,
            "core_planar": core_planar,
            "grid_k": k,
            "grid_spacing": _sp,
            "solve_status": solver.StatusName(st),
            "deletion_sets_capped": capped,
            "embedding_artifact": {
                "generator_id": "fary-grid-barycentric:v1",
                "rotation_system": {v: list(rot_real[v])
                                    for v in sorted(rot_real)},
                "face_structure": [list(f) for f in faces],
                "outer_face": list(outer),
                "skeleton_edges": sorted(sorted(e) for e in kc),
                "inserted_edges": sorted(sorted(e) for e in reinsert),
                "embedding_hash": _embedding_hash(rot_real, kc, reinsert),
            },
        }
        emitted.append({
            "pos": {v: pos[v][0] for v in pos},
            "y": {v: pos[v][1] for v in pos},
            "rows": row_list,
            "meta": meta,
        })
    return emitted
