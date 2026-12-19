# -*- coding: utf-8 -*-
"""v2.1 four-layer objective skeleton (task book §A, S1 first installment).

Selection order over placement candidates (the structural crossing
guarantee — owner red line #2):

    F   feasibility        hard-gate proxy (constructed gates) — a
                           candidate that fails F is not a candidate
    Q1  crossing stage     C* = min visual-crossing count over feasible
                           candidates (honest name best_observed_crossing;
                           three-state annotation proven_lower_bound /
                           best_observed / unresolved).  All further
                           comparison happens ONLY among candidates at
                           C* — form can never buy a crossing.
    Q2  form stage         min O_form = R_cost + order terms (count
                           caliber) + equidistance + loop readability +
                           breathing + length, compared in buckets
                           floor(O/Δ), Δ = max(0.5, 1e-3·|O|) (§A T-layer
                           precondition)
    T   tie-break          deterministic, form terms removed (WB N2):
                           T1 visual crossings → T2 routing crossing
                           pairs → T10 total length → T11 candidate index

R_cost additive pricing (§A3): c_kind category prior + λ1·turns +
λ2·detour excess + λ3·crowding, clamped to [0, 600] so a single edge
stays below one true crossing (1200 — Q1's domain, a different layer).
Per-edge component detail is recorded and travels to the certificate
routing layer (§D six-layer certificate).

Order terms are COUNTS (§A2): unmirrored mirrorable edges (B2 regret),
off-axis nodes, unmirrored nodes under a B1 mapping (0 when
not_applicable — UT10).  CV keeps its ratio caliber but is n-normalized
(§A2: 权重乘 n 归一).

Weights are versioned (WEIGHTS_VERSION): the JSONL baseline stores raw
features, so re-pricing offline never re-runs the engine (§E).

S1 scope note (honest): selection evidence is trial-time real-Router
output (same machinery for every candidate — a fair comparison); the
certificate keeps measuring the DELIVERED geometry as the single truth.
The four-layer selection is wired into the column family in S1 (the
poplog exam family); extending the candidate pool to the layered-grid
family is the second-installment work once the owner has judged the
poplog first-question score.
"""
import math

WEIGHTS_VERSION = "v21-s1-r1"

# ── R_cost additive pricing (§A3) ─────────────────────────────────────────
C_KIND = {"line": 0, "arc": 35, "poly": 60, "vg": 120, "detour": 150,
          "wrap": 200}
LAM1_TURNS = 20.0
LAM2_DETOUR = 30.0
LAM3_CROWD = 40.0
RCOST_CLAMP = 600.0          # single edge < one true crossing (1200)
CROSS_PRICE = 1200.0         # documentation anchor: Q1's unit

# ── O_form order-term weights (count caliber §A2) ─────────────────────────
W_S1_NODE = 60.0             # per unmirrored node under a valid B1 mapping
W_MIRR_EDGE = 75.0           # per unmirrored mirrorable (reciprocal) edge
W_AXIS_NODE = 90.0           # per off-axis node (axis reading)
W_CV_N = 60.0                # equidistance = W_CV_N · n · CV (ratio, n-norm)
W_LOOP_SELF_X = 50.0         # per loop-polygon self-intersection
BREATH_TARGET = 36.0         # min card gap target (px)
W_BREATH = 2.0               # per px below target
LEN_SCALE = 40.0             # length term = total px / LEN_SCALE

AXIS_TOL = 2.0               # on-axis tolerance (the UT5 threshold)
CROWD_RADIUS = 8.0           # λ3 proximity radius


def route_length(pts):
    out = 0.0
    for i in range(len(pts) - 1):
        out += math.hypot(pts[i + 1][0] - pts[i][0],
                          pts[i + 1][1] - pts[i][1])
    return out


def _turn_count(kind, pts):
    """λ1 caliber: interior direction-change vertices.  A straight line
    (2 points) has none; a polyline counts interior waypoints; an arc is
    one smooth bend (counted in c_kind, not doubled here)."""
    if kind == "arc" or len(pts) <= 2:
        return 0
    return len(pts) - 2


def _sample_dense(pts, step=6.0):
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


def crowd_counts(edges, routes):
    """λ3 caliber: for each edge, the number of DISTINCT foreign edges
    holding at least one dense sample within CROWD_RADIUS of this
    route's samples (shared-endpoint adherence exempted — the 1-2px
    meeting at a common card never counts)."""
    n = len(edges)
    samples = {}
    for i in range(n):
        info = routes.get(i) or {}
        samples[i] = _sample_dense([tuple(p) for p in info.get("points", [])])
    near = {}
    r2 = CROWD_RADIUS * CROWD_RADIUS
    for i in range(n):
        cnt = 0
        si = samples[i]
        for j in range(n):
            if j == i:
                continue
            ea, eb = edges[i]
            fa, fb = edges[j]
            if len({ea, eb} & {fa, fb}) > 0:
                continue          # shared endpoint: adherence exempt
            sj = samples[j]
            hit = False
            for (px, py) in si:
                for (qx, qy) in sj:
                    if (px - qx) ** 2 + (py - qy) ** 2 <= r2:
                        hit = True
                        break
                if hit:
                    break
            if hit:
                cnt += 1
        near[i] = cnt
    return near


def r_cost_edges(nodes_px, edges, routes):
    """Per-edge additive R_cost with full component detail (§A3).

    Returns {edge_index: {"edge": "a->b", "kind", "c_kind", "turns",
    "lam1_turns", "detour_px", "lam2_detour", "crowd_edges",
    "lam3_crowd", "route_len", "direct_len", "total"}} (total clamped to
    RCOST_CLAMP)."""
    out = {}
    crowd = crowd_counts(edges, routes)
    for i, (a, b) in enumerate(edges):
        info = routes.get(i) or {}
        pts = [tuple(p) for p in info.get("points", [])]
        kind = info.get("kind", "poly" if len(pts) > 2 else "line")
        A = nodes_px[a]
        B = nodes_px[b]
        direct = math.hypot(B[0] - A[0], B[1] - A[1])
        L = route_length(pts) if pts else direct
        turns = _turn_count(kind, pts)
        detour = max(0.0, L / max(direct, 1e-9) - 1.15) * direct
        ck = C_KIND.get(kind, C_KIND["poly"])
        lam1 = LAM1_TURNS * turns
        lam2 = LAM2_DETOUR * detour
        lam3 = LAM3_CROWD * crowd.get(i, 0)
        total = min(max(ck + lam1 + lam2 + lam3, 0.0), RCOST_CLAMP)
        out[i] = {"edge": f"{a}->{b}", "kind": kind, "c_kind": ck,
                  "turns": turns, "lam1_turns": round(lam1, 1),
                  "detour_px": round(detour, 1),
                  "lam2_detour": round(lam2, 1),
                  "crowd_edges": crowd.get(i, 0),
                  "lam3_crowd": round(lam3, 1),
                  "route_len": round(L, 1),
                  "direct_len": round(direct, 1),
                  "total": round(total, 1)}
    return out


def o_form(nodes_px, edges, routes, mirror_report=None,
           regret_s1_nodes=0, loop_self_x=0):
    """Q2 objective with per-term breakdown (terms themselves returned
    alongside the total so the certificate can show the composition)."""
    rc = r_cost_edges(nodes_px, edges, routes)
    r_total = sum(v["total"] for v in rc.values())

    xs = [nodes_px[v][0] for v in nodes_px]
    # dominant axis = median card center x (same caliber as the S2 report)
    axis_x = sorted(xs)[len(xs) // 2]
    off_axis = sum(1 for x in xs if abs(x - axis_x) > AXIS_TOL)

    if mirror_report is None:
        mirror_report = {"regret_S2_edges": 0, "mirrorable_edges": 0}
    reg_s2 = mirror_report.get("regret_S2_edges", 0)

    ys = sorted({nodes_px[v][1] for v in nodes_px
                 if abs(nodes_px[v][0] - axis_x) <= AXIS_TOL})
    gaps = [ys[i + 1] - ys[i] for i in range(len(ys) - 1)]
    if gaps:
        mean = sum(gaps) / len(gaps)
        var = sum((g - mean) ** 2 for g in gaps) / len(gaps)
        cv = math.sqrt(var) / mean if mean > 1e-9 else 0.0
    else:
        cv = 0.0
    n = len(nodes_px)
    min_gap = None
    vals = sorted(nodes_px.items())
    for i in range(len(vals)):
        for j in range(i + 1, len(vals)):
            (x1, y1, w1, h1) = (vals[i][1][0], vals[i][1][1],
                                vals[i][1][2], vals[i][1][3])
            (x2, y2, w2, h2) = (vals[j][1][0], vals[j][1][1],
                                vals[j][1][2], vals[j][1][3])
            dx = max(0.0, abs(x2 - x1) - (w1 + w2) / 2)
            dy = max(0.0, abs(y2 - y1) - (h1 + h2) / 2)
            g = math.hypot(dx, dy)
            min_gap = g if min_gap is None else min(min_gap, g)
    breathing = max(0.0, BREATH_TARGET - (min_gap or 0.0))

    total_len = 0.0
    for i in range(len(edges)):
        info = routes.get(i) or {}
        total_len += route_length([tuple(p) for p in
                                   info.get("points", [])])

    terms = {
        "r_cost": round(r_total, 1),
        "s1_node_regret": round(W_S1_NODE * regret_s1_nodes, 1),
        "mirror_regret": round(W_MIRR_EDGE * reg_s2, 1),
        "axis_regret": round(W_AXIS_NODE * off_axis, 1),
        "equidistance": round(W_CV_N * n * cv, 1),
        "loop_read": round(W_LOOP_SELF_X * loop_self_x, 1),
        "breathing": round(W_BREATH * breathing, 1),
        "length": round(total_len / LEN_SCALE, 1),
    }
    terms_total = sum(terms.values())
    detail = {"terms": terms, "total": round(terms_total, 1),
              "raw": {"cv_pitch": round(cv, 4), "off_axis_nodes": off_axis,
                      "regret_S1_nodes": regret_s1_nodes,
                      "regret_S2_edges": reg_s2,
                      "min_card_gap": round(min_gap, 1) if min_gap is not None else None,
                      "total_len_px": round(total_len, 1),
                      "loop_self_x": loop_self_x},
              "r_cost_edges": rc,
              "weights_version": WEIGHTS_VERSION}
    return detail


def _bucket(o_total):
    return math.floor(o_total / max(0.5, 1e-3 * abs(o_total)))


def select(evals, proven_lower_bound=None):
    """F → Q1 → Q2 → T over candidate evaluations.

    evals: [{"name": str, "gate_ok": bool, "visual_crossings": int,
             "route_pairs": int, "o": o_form(...) dict, "index": int}]
    proven_lower_bound: an ENGINE-PROVEN lower bound on the true minimum
    crossing number (e.g. 0 for a planar graph via the planarity probe).
    None = unresolved.

    Returns the decision record (winner name, C* with its three-state
    annotation, the winning O_form, and the per-candidate ledger) or
    None when no candidate is feasible (caller keeps the historical
    fallback)."""
    feas = [e for e in evals if e.get("gate_ok")]
    if not feas:
        return None
    c_star = min(e["visual_crossings"] for e in feas)
    if proven_lower_bound is not None and proven_lower_bound == c_star:
        state = "proven_lower_bound"
    elif proven_lower_bound is not None:
        state = "best_observed"     # bound exists but is not tight
    else:
        state = "unresolved" if c_star > 0 else "best_observed"
    pool = [e for e in feas if e["visual_crossings"] == c_star]
    b_star = min(_bucket(e["o"]["total"]) for e in pool)
    pool2 = [e for e in pool if _bucket(e["o"]["total"]) == b_star]
    win = min(pool2, key=lambda e: (e["visual_crossings"],
                                    e["route_pairs"],
                                    e["o"]["raw"]["total_len_px"],
                                    e["index"]))
    ledger = [{"name": e["name"], "gate_ok": e.get("gate_ok", False),
               "visual_crossings": e["visual_crossings"],
               "route_pairs": e["route_pairs"],
               "o_form_total": e["o"]["total"],
               "o_form_terms": e["o"]["terms"],
               "bucket": _bucket(e["o"]["total"]),
               "at_c_star": e["visual_crossings"] == c_star}
              for e in evals]
    return {"winner": win["name"], "winner_index": win["index"],
            "best_observed_crossing": c_star,
            "crossing_state": state,
            "proven_lower_bound": proven_lower_bound,
            "o_form": win["o"], "ledger": ledger,
            "weights_version": WEIGHTS_VERSION}
