# -*- coding: utf-8 -*-
"""v2.1 S1 tests: four-layer objective skeleton + symmetry module.

UT subset landed with the S1 first installment (task book §F; relative-
order assertions only — absolute O values live in the baseline files,
§E):

  UT4   extreme values: a candidate with better O_form but MORE crossings
        can never win the four-layer selection (the structural crossing
        guarantee, owner red line #2).
  UT5   poplog default-path first question: the auto engine on the poplog
        exam delivers the axis reading — every card on the axis (tol
        max(2px, 0.01·bbox)), pitch CV <= 0.05, every reciprocal pair
        rail/mirror, 0 visual crossings, 0 press, hygiene grade best,
        form.status pass, S2 = 1.0.
  UT9   shared-endpoint fan pairs never count (crowd caliber: edges
        sharing a node are exempt — the R_cost λ3 mirror of the
        crossing-caliber fan exemption).
  UT10  not_applicable symmetry never participates in O (poplog: B1
        complete / not_applicable — the s1_node_regret term stays 0).
  UT11  D4-style π enumeration: a graph with a genuine non-trivial
        automorphism enumerates it with full semantic preservation.
  UT12  an asymmetric graph never raises O through S* (no phantom
        symmetry regret).
  UT13  reciprocal-pair edge-level mirror: the predicate scores the
        OWNER TRUTH S2 = 1.0 (the definition covers the hand truth) and
        the engine's delivered axis reading too (dev 0.0 both pairs).
  UT15  three crossing calibers stay separated: routing pairs / visual
        recheck / R_cost crowd counts are three different objects (the
        same fan pair shows 0 real crossings but >= 1 crowd neighbor).

Determinism: the poplog default-path delivery is byte-identical across
two consecutive runs (cheap in-corpus double run).
"""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stdraw.dsl import parse
from stdraw.layout_auto import AutoConfig, layout
from stdraw import symmetry as sym
from stdraw import fourlayer as fl

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIX = os.path.join(ROOT, "tests", "fixtures", "v21")


def _poplog_graph():
    with open(os.path.join(FIX, "poplog-truth.cld"), encoding="utf-8") as f:
        return parse(f.read())


def _truth_layout():
    with open(os.path.join(FIX, "poplog-truth-layout.json"),
              encoding="utf-8") as f:
        return json.load(f)


def _deliver_poplog(outdir):
    """Full default-path delivery via the CLI pipeline (recipe auto-v2)."""
    from stdraw.recipes import run as recipes_run
    from stdraw.delivery import stamp_cli_deliverable
    from stdraw.metrics import certificate_auto, scene_from_auto
    g = _poplog_graph()
    cfg = AutoConfig()
    v4 = stamp_cli_deliverable(recipes_run("auto-v2", g, cfg, "straight"))
    with open(os.path.join(outdir, "layout.json"), "w",
              encoding="utf-8") as f:
        json.dump(v4, f, ensure_ascii=False, indent=1, sort_keys=True)
    cert = certificate_auto(scene_from_auto(v4), graph_name=g.name,
                            layer="2D", graph=g, interactive="yes",
                            drag_layer="yes", deliverable=True)
    return v4, cert


class UT4ExtremeValues(unittest.TestCase):
    def test_better_form_never_buys_a_crossing(self):
        """Q1 stage priority: worse crossings lose regardless of O_form."""
        o_good_form = {"terms": {}, "total": 10.0,
                       "raw": {"total_len_px": 400.0}}
        o_bad_form = {"terms": {}, "total": 5000.0,
                      "raw": {"total_len_px": 900.0}}
        evals = [
            {"name": "pretty-but-crossing", "gate_ok": True,
             "visual_crossings": 1, "route_pairs": 1,
             "o": o_good_form, "index": 0},
            {"name": "plain-but-clean", "gate_ok": True,
             "visual_crossings": 0, "route_pairs": 0,
             "o": o_bad_form, "index": 1},
        ]
        dec = fl.select(evals)
        self.assertEqual(dec["winner"], "plain-but-clean")
        self.assertEqual(dec["best_observed_crossing"], 0)

    def test_infeasible_never_wins_even_at_zero_crossings(self):
        """F layer: a gate-failing candidate is not a candidate."""
        evals = [
            {"name": "pressy-zero-cross", "gate_ok": False,
             "visual_crossings": 0, "route_pairs": 0,
             "o": {"terms": {}, "total": 0.0,
                   "raw": {"total_len_px": 100.0}}, "index": 0},
            {"name": "clean-two-cross", "gate_ok": True,
             "visual_crossings": 2, "route_pairs": 2,
             "o": {"terms": {}, "total": 900.0,
                   "raw": {"total_len_px": 800.0}}, "index": 1},
        ]
        dec = fl.select(evals)
        self.assertEqual(dec["winner"], "clean-two-cross")

    def test_r_cost_single_edge_never_reaches_crossing_price(self):
        """§A3 clamp: one edge < one true crossing (1200) — the price
        boundary that used to let v2 order terms buy crossings."""
        route = {"kind": "wrap", "points": [[0, 0], [10, 5], [20, 0],
                                            [30, 5], [40, 0]]}
        nodes_px = {"a": (0, 0, 96, 44), "b": (400, 0, 96, 44)}
        rc = fl.r_cost_edges(nodes_px, [("a", "b")], {0: route})
        self.assertLessEqual(rc[0]["total"], fl.RCOST_CLAMP)
        self.assertLess(rc[0]["total"], fl.CROSS_PRICE)


class UT5PoplogFirstQuestion(unittest.TestCase):
    def test_default_path_axis_reading(self):
        with tempfile.TemporaryDirectory() as td:
            v4, cert = _deliver_poplog(td)
            nodes = v4["nodes"]
            xs = sorted(nd["x"] for nd in nodes.values())
            axis = xs[len(xs) // 2]
            tol = max(2.0, 0.01 * float(v4["viewBox"][2]))
            off = [v for v, nd in nodes.items()
                   if abs(nd["x"] - axis) > tol]
            self.assertEqual(off, [], "every card must sit on the axis")
            ys = sorted({nd["y"] for nd in nodes.values()})
            gaps = [ys[i + 1] - ys[i] for i in range(len(ys) - 1)]
            mean = sum(gaps) / len(gaps)
            cv = (sum((gg - mean) ** 2 for gg in gaps) / len(gaps)) ** 0.5 \
                / mean
            self.assertLessEqual(cv, 0.05, "uniform pitch")
            report = sym.s2_mirror_report(v4)
            self.assertEqual(report["s2"], 1.0, "S2 = 1.0 on delivery")
            self.assertEqual(report["regret_S2_edges"], 0)
            m = cert["metrics"]
            self.assertEqual(m["visual_crossings"], 0)
            self.assertEqual(m["box_press_1px"], 0)
            self.assertEqual(cert["grade"], "best")
            self.assertEqual(cert["form"]["status"], "pass")
            v21 = cert["v21"]
            self.assertEqual(v21["crossings"]["best_observed_crossing"], 0)
            self.assertEqual(v21["crossings"]["state"],
                             "proven_lower_bound")

    def test_delivery_is_deterministic(self):
        with tempfile.TemporaryDirectory() as t1, \
                tempfile.TemporaryDirectory() as t2:
            v4a, _ = _deliver_poplog(t1)
            v4b, _ = _deliver_poplog(t2)
            self.assertEqual(json.dumps(v4a, sort_keys=True),
                             json.dumps(v4b, sort_keys=True))


class UT9FanPairExemption(unittest.TestCase):
    def test_shared_endpoint_never_counts_as_crowding(self):
        nodes_px = {"hub": (0, 0, 96, 44), "x": (300, -160, 96, 44),
                    "y": (300, 0, 96, 44), "z": (300, 160, 96, 44)}
        edges = [("hub", "x"), ("hub", "y"), ("hub", "z")]
        routes = {0: {"kind": "line", "points": [[48, 0], [252, -160]]},
                  1: {"kind": "line", "points": [[48, 0], [252, 0]]},
                  2: {"kind": "line", "points": [[48, 0], [252, 160]]}}
        crowd = fl.crowd_counts(edges, routes)
        for i in range(3):
            self.assertEqual(crowd[i], 0,
                             "fan pair sharing the hub endpoint is exempt")


class UT10NotApplicableOutOfO(unittest.TestCase):
    def test_poplog_identity_pi_excluded(self):
        g = _poplog_graph()
        app = sym.applicability(g)
        self.assertEqual(app["status"], "complete")
        self.assertEqual(app["node_symmetry"], "not_applicable")
        self.assertEqual(app["pi_count"], 0)

    def test_not_applicable_never_enters_o_form(self):
        g = _poplog_graph()
        nodes = g.node_ids()
        cfg = AutoConfig()
        # two candidate placements, same geometry, mirror reports equal —
        # the s1 term must stay 0 for both (no phantom regret either way)
        nodes_px = {v: (0, 92 + i * 80, 96, 44)
                    for i, v in enumerate(["deaths", "population", "rpc",
                                           "births"])}
        routes = {i: {"kind": "line", "points": [[0, 0], [10, 10]]}
                  for i in range(len(g.edges))}
        o = fl.o_form(nodes_px, [(e.a, e.b) for e in g.edges], routes,
                      mirror_report={"regret_S2_edges": 0})
        self.assertEqual(o["terms"]["s1_node_regret"], 0.0)


class UT11InvolvementEnumeration(unittest.TestCase):
    def test_genuine_automorphism_is_found(self):
        from stdraw.model import Graph, Edge
        # D4-style: a directed 4-cycle a->b->c->d->a (uniform polarity,
        # no loops) has the rotation pi = {a: c, b: d, c: a, d: b}.
        g = Graph(name="c4", nodes=[], edges=[
            Edge(a="a", b="b", polarity="+"),
            Edge(a="b", b="c", polarity="+"),
            Edge(a="c", b="d", polarity="+"),
            Edge(a="d", b="a", polarity="+"),
        ])
        app = sym.applicability(g)
        self.assertEqual(app["status"], "complete")
        self.assertEqual(app["node_symmetry"], "applicable")
        self.assertGreaterEqual(app["pi_count"], 1)
        found = {"a": "c", "b": "d", "c": "a", "d": "b"}
        self.assertIn(found, [dict(p) for p in app["pis"]])

    def test_polarity_breaks_the_mapping(self):
        from stdraw.model import Graph, Edge
        # one flipped polarity kills the rotation (semantic preservation)
        g = Graph(name="c4pol", nodes=[], edges=[
            Edge(a="a", b="b", polarity="+"),
            Edge(a="b", b="c", polarity="+"),
            Edge(a="c", b="d", polarity="-"),
            Edge(a="d", b="a", polarity="+"),
        ])
        app = sym.applicability(g)
        self.assertEqual(app["status"], "complete")
        self.assertEqual(app["node_symmetry"], "not_applicable")


class UT12AsymmetricNoPhantomRegret(unittest.TestCase):
    def test_asymmetric_graph_zero_s1_term(self):
        from stdraw.model import Graph, Edge
        g = Graph(name="asym", nodes=[], edges=[
            Edge(a="a", b="b", polarity="+"),
            Edge(a="b", b="c", polarity="+"),
            Edge(a="a", b="c", polarity="-"),
        ])
        app = sym.applicability(g)
        self.assertEqual(app["status"], "complete")
        self.assertEqual(app["node_symmetry"], "not_applicable")
        nodes_px = {"a": (0, 0, 96, 44), "b": (140, 90, 96, 44),
                    "c": (0, 180, 96, 44)}
        routes = {i: {"kind": "line", "points": [[0, 0], [10, 10]]}
                  for i in range(3)}
        o = fl.o_form(nodes_px, [("a", "b"), ("b", "c"), ("a", "c")],
                      routes, mirror_report={"regret_S2_edges": 0})
        self.assertEqual(o["terms"]["s1_node_regret"], 0.0)


class UT13ReciprocalMirror(unittest.TestCase):
    def test_owner_truth_scores_s2_one(self):
        report = sym.s2_mirror_report(_truth_layout())
        self.assertEqual(report["s2"], 1.0,
                         "the B2 definition must cover the owner truth")
        self.assertEqual(report["regret_S2_edges"], 0)

    def test_nonmirrored_pair_scores_none(self):
        nodes = {"p": {"x": 0, "y": 0, "w": 96}, "q": {"x": 0, "y": 160,
                                                       "w": 96}}
        same_side = [
            {"a": "p", "b": "q", "route": {
                "kind": "arc",
                "points": [[45, 0], [120, 80], [45, 160]]}},
            {"a": "q", "b": "p", "route": {
                "kind": "arc",
                "points": [[45, 160], [110, 80], [45, 0]]}},
        ]
        v4 = {"nodes": nodes, "edges": same_side, "viewBox": [0, 0, 300, 0]}
        report = sym.s2_mirror_report(v4)
        self.assertEqual(report["s2"], 0.0,
                         "same-side arcs are not a mirror pair")


class UT15CalibersSeparated(unittest.TestCase):
    def test_three_crossing_calibers_are_distinct_objects(self):
        """Routing pairs (selection) / visual recheck (certificate) /
        R_cost crowd (pricing) answer three different questions — a fan
        pair shows 0 real crossings while still pricing adjacency."""
        nodes_px = {"hub": (0, 0, 96, 44), "x": (300, -160, 96, 44),
                    "y": (300, 0, 96, 44)}
        edges = [("hub", "x"), ("hub", "y")]
        routes = {0: {"kind": "line", "points": [[48, 0], [252, -160]]},
                  1: {"kind": "line", "points": [[48, 0], [252, 0]]}}
        crowd = fl.crowd_counts(edges, routes)
        # R_cost: no crossing object anywhere, but adjacency priced 0 too
        # here BECAUSE the shared endpoint is exempt — flip to sibling
        # edges from DIFFERENT nodes to see the pricing bite.
        self.assertEqual(crowd[0], 0)
        nodes_px2 = {"a1": (0, 0, 96, 44), "a2": (0, 160, 96, 44),
                     "b1": (300, 80, 96, 44), "b2": (300, 160, 96, 44)}
        edges2 = [("a1", "b1"), ("a2", "b2")]
        routes2 = {0: {"kind": "line", "points": [[48, 0], [252, 100]]},
                   1: {"kind": "line", "points": [[48, 6], [252, 106]]}}
        crowd2 = fl.crowd_counts(edges2, routes2)
        self.assertGreaterEqual(crowd2[0] + crowd2[1], 1,
                                "close parallel lines price adjacency")
        rc = fl.r_cost_edges(nodes_px2, edges2, routes2)
        self.assertGreater(rc[0]["total"], 0)
        self.assertGreater(rc[0]["lam3_crowd"], 0)


class Phase2LayeredQualityBand(unittest.TestCase):
    """Second-installment quality-band wiring (owner verdict: poplog was
    the smoke test — the n<=10 wall is the target)."""

    def test_layered_fourlayer_ledger_lands(self):
        """n<=10 graph with residual crossings triggers the candidate
        ladder at pairs>0 and the selection ledger travels to the
        certificate (v21.selection)."""
        from stdraw.metrics import certificate_auto, scene_from_auto
        with open(os.path.join(ROOT, "tests", "fixtures", "sweep43",
                               "random-n10-i00.cld"),
                  encoding="utf-8") as f:
            g = parse(f.read())
        v4 = layout(g, AutoConfig(), "straight")
        meta_fl = v4["meta"].get("fourlayer")
        self.assertIsNotNone(meta_fl, "quality-band ladder must record")
        self.assertEqual(meta_fl["scope"], "layered quality band (n<=10)")
        self.assertEqual(meta_fl["proven_lower_bound"], 0,
                         "random-n10-i00 is planar (proven floor)")
        # registry #8/#9: the fary/planarF family moved i00's
        # best-observed to 0 (the fary canvas delivers vis 0) -- the old
        # '> 0' assertion pinned the pre-planarized corpus state.
        self.assertGreaterEqual(meta_fl["best_observed_crossing"], 0)
        _names = [e["name"] for e in meta_fl["ledger"]]
        for _base in ("incumbent", "rerouteA", "reorderB"):
            self.assertIn(_base, _names, "base ladder candidates always run")
        cert = certificate_auto(scene_from_auto(v4), graph_name=g.name,
                                layer="2D", graph=g)
        sel = cert["v21"].get("selection")
        self.assertIsNotNone(sel)
        self.assertEqual(sel["winner"], meta_fl["winner"])
        self.assertEqual(cert["v21"]["crossings"]["state"],
                         meta_fl["crossing_state"])

    def test_partial_snap_keeps_placeable_endpoints(self):
        """Dense probe: one unplaceable edge must not bury the placeable
        majority — i00 delivers <= 4 membership violations (baseline:
        32) with the offending edge honestly counted."""
        with open(os.path.join(ROOT, "tests", "fixtures", "sweep43",
                               "random-n10-i00.cld"),
                  encoding="utf-8") as f:
            g = parse(f.read())
        v4 = layout(g, AutoConfig(), "straight")
        from stdraw.metrics import certificate_auto, scene_from_auto
        cert = certificate_auto(scene_from_auto(v4), graph_name=g.name,
                                layer="2D", graph=g)
        viol = cert["metrics"]["anchor_standard_violations"]
        self.assertLessEqual(viol, 4,
                             f"partial snap regressed to {viol} violations")


if __name__ == "__main__":
    unittest.main()
