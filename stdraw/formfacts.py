# -*- coding: utf-8 -*-
"""Delivered-geometry form facts (v2.1 S1 · judgment-page banner source).

Owner red line #1: the form banner recomputes its facts FROM THE
DELIVERED GEOMETRY (the layout dict the render consumes) and NEVER
reads certificate declaration fields.  This module is the single source
of those banner facts: given the v4 layout dict it measures the axis
composition (on-axis rate, pitch CV), the B2 reciprocal-pair mirror
state, and the mutual-pair separation — the same predicates the
certificate's structure layer uses (symmetry.s2_mirror_report), run
here on the render-side copy of the geometry.

Pure function library: no engine imports beyond the predicate modules,
no I/O, deterministic.
"""
import math

from . import symmetry as _sym

AXIS_TOL = 2.0        # on-axis tolerance (the UT5 threshold)
CV_TOL = 0.05         # the UT5 equidistance threshold


def form_facts(v4: dict) -> dict:
    """Measure form facts from a delivered layout dict (v4).

    Returns a JSON-ready dict with one-entry-per-fact rows:
      {key, label, value, pass, threshold} — pass is None when the fact
      is informational (no threshold semantics in S1)."""
    nodes = v4["nodes"]
    xs = sorted(nd["x"] for nd in nodes.values())
    axis_x = xs[len(xs) // 2]
    off = [v for v, nd in nodes.items() if abs(nd["x"] - axis_x) > AXIS_TOL]
    on_axis_rate = (len(nodes) - len(off)) / len(nodes) if nodes else 0.0
    tol = max(AXIS_TOL, 0.01 * float(v4["viewBox"][2]))

    ys = sorted({nd["y"] for nd in nodes.values()
                 if abs(nd["x"] - axis_x) <= AXIS_TOL})
    gaps = [ys[i + 1] - ys[i] for i in range(len(ys) - 1)]
    if gaps:
        mean = sum(gaps) / len(gaps)
        cv = (math.sqrt(sum((gg - mean) ** 2 for gg in gaps) / len(gaps))
              / mean if mean > 1e-9 else 0.0)
    else:
        cv = 0.0

    mirror = _sym.s2_mirror_report(v4)
    pairs = mirror.get("pairs", [])
    min_sep = None
    for pp in pairs:
        if pp.get("sep") is not None:
            min_sep = pp["sep"] if min_sep is None else min(min_sep,
                                                            pp["sep"])
    n_pairs = len(pairs)
    n_mirror = sum(1 for pp in pairs
                   if pp["shape"] in ("mirror", "rail"))

    facts = [
        {"key": "axis", "label": "on-axis cards",
         "value": f"{len(nodes) - len(off)}/{len(nodes)} (axis x={axis_x:g}, tol {tol:.1f}px)",
         "pass": len(off) == 0, "threshold": "all on axis"},
        {"key": "pitch_cv", "label": "axis pitch CV",
         "value": f"{cv:.3f}" if gaps else "n/a (single row)",
         "pass": (cv <= CV_TOL) if gaps else None,
         "threshold": f"<= {CV_TOL}"},
        {"key": "mirror_pairs", "label": "reciprocal pairs mirrored (B2)",
         "value": f"{n_mirror}/{n_pairs}" + (
             " (" + "; ".join(f"{pp['a']}<->{pp['b']}:{pp['shape']}"
                              for pp in pairs) + ")" if pairs else ""),
         "pass": (n_mirror == n_pairs) if n_pairs else None,
         "threshold": "mirror | rail per pair"},
        {"key": "s2", "label": "S2 edge-mirror score",
         "value": f"{mirror.get('s2'):.2f}" if mirror.get("s2") is not None
         else "n/a (no reciprocal pair)",
         "pass": None, "threshold": None},
    ]
    if min_sep is not None:
        facts.append({"key": "mutual_sep", "label": "mutual-pair min separation",
                      "value": f"{min_sep:.1f}px", "pass": min_sep >= 4.0,
                      "threshold": ">= 4px"})
    return {"facts": facts,
            "form_ok": all(f["pass"] is not False for f in facts)}


def banner_html(v4: dict, theme: dict) -> str:
    """Render the form-facts banner (judgment-page form facts strip).

    Geometry-only input; certificate fields are never consulted."""
    ff = form_facts(v4)
    ok_c = theme.get("ok", "#2f7d4f")
    bad_c = theme.get("bad", "#b3392e")
    rows = "".join(
        '<tr><td>{}</td><td class="{}">{}</td><td class="note">{}</td></tr>'
        .format(html_escape(f["label"]),
                ("ffb-pass" if f["pass"] is True else
                 "ffb-fail" if f["pass"] is False else "ffb-info"),
                html_escape(str(f["value"])),
                html_escape(f.get("threshold") or ""))
        for f in ff["facts"])
    seal = ("FORM PASS" if ff["form_ok"] else "FORM FAIL")
    seal_c = ok_c if ff["form_ok"] else bad_c
    return (f'<div class="cert ffb"><h3>Form facts <span class="ffb-seal" '
            f'style="color:{seal_c}">{seal}</span> <span class="note">'
            f'(recomputed from the delivered geometry — certificate '
            f'declarations are never read)</span></h3><table class="ffb-t">'
            f'{rows}</table></div>')


def html_escape(s: str) -> str:
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))
