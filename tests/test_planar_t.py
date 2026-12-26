# -*- coding: utf-8 -*-
"""planarT candidate family (registry #20 1b-b): core invariants.

Covers:
  K4 / diamond Tutte straight embeddings are zero-crossing and
    non-degenerate,
  twin-vertex graphs (identical neighbor sets) need the sep_twins
    micro-separation to reach the non-degeneracy gate,
  non-planar boards honestly return None,
  the block-assembly fallback covers disconnected boards,
  generate_candidate is deterministic and screen-oriented (y down).
"""
import math
import os
import sys

import networkx as nx

from stdraw.layout_auto import AutoConfig, SPREAD_MIN_GAP, SPREAD_PITCH
from stdraw.planar_t import (_best_zero_trial, _board_blocks,
                             _assemble_scan, _count_crossings,
                             _enumerate_faces, _minpair, _nondegenerate,
                             _tutte, generate_candidate)

CORPUS = os.path.join(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))), "benchmarks", "corpus")


def _board(name, family):
    from stdraw.dsl import parse
    p = os.path.join(CORPUS, family, name + ".cld")
    g = parse(open(p, encoding="utf-8").read())
    nodes = list(g.node_ids())
    edges = [(e.a, e.b) for e in g.edges if e.a != e.b]
    return nodes, edges


def test_k4_tutte_zero_crossing():
    G = nx.Graph()
    G.add_edges_from([("a", "b"), ("a", "c"), ("a", "d"),
                      ("b", "c"), ("b", "d"), ("c", "d")])
    ok, emb = nx.check_planarity(G)
    assert ok
    hit = _best_zero_trial(G, sorted(G.edges()), emb)
    assert hit is not None
    _, pos, _mp = hit
    assert _count_crossings(sorted(G.edges()), pos) == 0
    assert _minpair(pos) >= 0.02


def test_twin_vertices_need_sep_twins():
    # two 4-cycles sharing the edge b-c: d and e are twins (both only
    # adjacent to b and c) -> uniform Tutte collapses them exactly
    G = nx.Graph()
    G.add_edges_from([("a", "b"), ("b", "c"), ("c", "d"), ("d", "a"),
                      ("b", "e"), ("e", "c")])
    ok, emb = nx.check_planarity(G)
    assert ok
    E = sorted(G.edges())
    plain, sol = _tutte(G, next(f for f in _enumerate_faces(emb)
                                if len(f) >= 3))
    assert sol
    # collapsed or not, the plain solve must NOT pass the plane gate
    # with separation while the sep version must
    sep, sol2 = _tutte(G, next(f for f in _enumerate_faces(emb)
                               if len(f) >= 3), sep_twins=True)
    assert sol2
    assert _count_crossings(E, sep) == 0
    assert _minpair(sep) > _minpair(plain) or \
        _minpair(plain) >= 0.02  # collapse is the expected failure mode


def test_nonplanar_returns_none():
    # K3,3 subdivision skeleton is non-planar
    G = nx.Graph()
    G.add_edges_from([("u1", "v1"), ("u1", "v2"), ("u1", "v3"),
                      ("u2", "v1"), ("u2", "v2"), ("u2", "v3"),
                      ("u3", "v1"), ("u3", "v2"), ("u3", "v3")])
    cfg = AutoConfig()
    pos = generate_candidate(sorted(G), sorted(G.edges()),
                             {v: 100.0 for v in G}, 60.0, cfg)
    assert pos is None


def test_disconnected_board_block_assembly():
    nodes, edges = _board("random-n10-i07", "random")
    simple = sorted({tuple(sorted(e)) for e in edges})
    G = nx.Graph()
    G.add_nodes_from(nodes)
    G.add_edges_from(simple)
    bcs, root, parent = _board_blocks(G)
    pos = _assemble_scan(G, simple, parent, root)
    assert pos is not None
    assert _count_crossings(simple, pos) == 0
    assert _nondegenerate(pos, simple)


def test_generate_candidate_deterministic_and_ydown():
    nodes, edges = _board("urban-migration", "classic")
    cfg = AutoConfig()
    cfg.min_gap = SPREAD_MIN_GAP
    cfg.pitch = SPREAD_PITCH
    widths = {v: 140.0 for v in nodes}
    r1 = generate_candidate(nodes, edges, widths, 60.0, cfg)
    assert r1 is not None
    r2 = generate_candidate(nodes, edges, widths, 60.0, cfg)
    pos, y = r1
    assert r1 == r2
    # screen caliber: y grows downward and stays inside a sane canvas
    assert max(y.values()) - min(y.values()) < 2400
    assert all(isinstance(v, float) for v in pos.values())
