# Changelog

Notable user-visible changes to **stdraw**. Entries before 0.8.0 are not
reproduced here; the engineering version history lives in
[AGENTS.md](AGENTS.md) ("Version" section) — pointer, not a copy.

## 0.13.0 — unreleased (planarity-native candidates + manual portfolio, the 11..20 tier closing)

- **planarT candidate family** (`--autov2` default path): combinatorial
  embedding (nx PlanarEmbed, all outer-face trials) x Tutte
  straight-line construction with a three-stage rescue chain (outer-ring
  jitter / asymmetric edge weights / twin-vertex micro-separation) plus
  radial block assembly for cut-vertex and disconnected boards - 36 of
  40 planar boards hold a proven zero-crossing straight embedding;
  adopted winners carry the full delivery chain (anchors=null caliber,
  engine-chosen anchors beat geometrically inferred ones).
- **--portfolio-manual**: hand-calibrated layouts join the n>10
  portfolio as delivered-caliber finalists (strict adoption, ties keep
  layered; user-authority anchor annotations travel through).
- **Certificate diagnostics**: non-planar boards now carry a
  Kuratowski subdivision witness (K5/K3,3 kind by branch-degree
  signature) with an honest note separating essential crossings from
  layout crossings; 43-board census: 39 planar / 4 non-planar.
- **Comparator six-tuple**: anchor-standard violations join the
  hard-gate block of the delivered-defect tuple (floor gate was
  previously invisible to adoption - measured: a finalist won the
  comparison while the grade layer demoted the board).
- **Hotspot reroute anchor re-guarantee**: after a visual hotspot
  reroute the router re-snaps endpoints (idempotent), fixing the
  evaluate-vs-deliver ast divergence (measured: credit certified_b
  restored).
- **Tier status**: 11..20 at 25/30 (83%) certified_b-or-better
  (climate best = first pure-automatic zero-crossing best of the
  tier); 43/43 determinism, 412 tests green.

## 0.12.0 — 2026-12-26 (the stdraw20 v2.1 S1 line)$

First release cut on the **stdraw20** line (repo renamed from stdraw;
development continues on the `table-veto` branch against the registered
43-figure corpus).  Highlights of the v2.1 S1 campaign so far:

- **v2.1 four-layer objective skeleton** (F feasibility -> Q1 crossing
  stage with the three-state best-observed annotation -> Q2 O_form
  additive pricing -> deterministic T tie-break) wired into the column
  and layered-grid families; per-edge R_cost component detail travels
  on the certificate (v21.routing).
- **Quality-band candidate ladder** on the layered family: index +
  positional barycenter sweeps, minimum-feedback-arc-set re-layering
  (exact subset DP), gated reorder, dense partial anchor-snap retry.
- **Candidate-level delivered-caliber probing**: every ladder candidate
  replays its own delivery and the comparator counts on the assembled
  canvas (the trial-vs-delivered inversion class eliminated).
- **Band directive v2** (owner 2026-12-20): n<=10 must reach human
  level; 11..20 target certified_b (80%); 21..30 target certified_c
  (60%, hygiene floor + disclosed crossings — the tier revived);
  n>30 no graded contract.



## 1.0.0 (internal milestone, never published as a tag/release) — 2026-12-09

**First independent major version** (jacky ruling: this fork does not
follow upstream stdraw's numbering).  1.0.0 = the 30-graph reference
corpus fully delivered through the manual interaction protocol —
**BEST 23 + certified_b 7, zero uncertified** (dense 8/8 · typical
12/12 · sparse 10/10) — with the graded ladder, manual pipeline and
release surfaces all current.  Historical 0.8.0-era archives remain a
separate era; certificates produced before this bump carry 0.8.0.

### Added / Changed

- everything listed under **Unreleased** above (manual interaction
  pipeline, free-straight preference, docs unfrozen), now released.
- table §1.1 revised (owner taste rulings beer/fc/hm): off-axis mutual
  pairs deliver as straight parallel rails first; the lens remains only
  when the rail cannot separate.  §3.3 voluntary-arc floor revised
  10% → 6% (the delivered corpus bows 6.8–8.7%).  Conformance of the
  final 30 deliveries: **match 577 → 612 / 624 (98.1%)**, all 12
  remaining divergences disclosed hand-taste or router-decided forms.

## 0.8.0 — 2026-11-11

UI-A theme baseline (drawing-office style, spec:
[docs/ui-theme-spec-a.md](docs/ui-theme-spec-a.md)) — a declared
major-version visual baseline. Engine behavior (parsing, placement,
routing, certificates, gates) is unchanged by this release; what changes
is the delivered look, in both tiers:

### 2D

- **Light tier redefined — "tracing paper"**: parchment page ground with a
  dotted canvas grid and ink-line cards, replacing the amber-carded look;
  the amber / sky-blue polarity inks remain the only two chromatic accents
  on the canvas.
- **Dark tier redefined — "midnight ink"**: faint blue-black ground with
  neutral steel-gray containers and grid, replacing the slate look; the
  polarity inks stay the sole color carriers.
- **Card corner radius 14** (large step of the three-step corner scale).
- **Canvas grid backdrop**: dotted grid rendered under the diagram
  (render-layer only; the edge hit layer remains un-occluded).
- **Certificate as engineering title block**: the quality-certificate
  panel is styled as a drawing title block and deliberately keeps square
  corners (it does not follow the card radius).

### 3D

- **Light stage added**: first light theme for the 3D layer — structure
  and placement unchanged, colors derived from the A light tokens.
- **Dark tier frozen**: the existing dark 3D values are frozen
  byte-for-byte — zero changes.

No routing, placement, certificate-gate or API changes are included in
this entry.
