[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Bruskots/makefun-mst-blitz-20261211/rank.svg)](https://make.fun/leaderboard/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Bruskots/makefun-mst-blitz-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz — Fastest Solver

Entry for the [make.fun bounty "Minimum Spanning Tree Blitz: Fastest Solver Wins"](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) ($2 prize, free entry).

`main.py` reads one undirected weighted graph and writes the total weight of
its minimum spanning tree — or `-1` when the graph is not connected.

## How it works

Kruskal's algorithm with an inlined union-find (path halving + union by
size), tuned for the contest's CPU-time scoring:

- one bulk read and C-level `split`/`int` parsing of the whole input;
- edges built with C-level `zip` over strided slices and sorted by weight
  with the C-level tuple sort;
- the scan stops as soon as `n - 1` tree edges are found, and a graph with
  fewer than `n - 1` edges is answered `-1` without sorting;
- exact Python integer arithmetic throughout — weights go up to `2**62 - 1`
  and answers can exceed `2**63`, so no floats anywhere.

## Input / output

The grader runs `main.py` once per test case with Python 3.13 (standard
library only). The program reads the graph from `/input/<id>.in` (the only
file in `/input`) and writes its answer to `/output/<id>.out`.

Input format: the first line holds `n` (vertices) and `m` (edges); each of
the next `m` lines holds `u v w`, an undirected edge between 0-based
vertices `u` and `v` of weight `w`. Loops and repeated edges are allowed.
Output: a single line with the MST total weight, `-1` if disconnected,
`0` for a single-vertex graph.

## Run it locally

```sh
mkdir -p /input /output
cp mygraph.in /input/
python3 main.py
cat /output/mygraph.out
```

## Verification

- All 7 public examples from the kit pass (answers 6, -1, 7, 0, -1,
  13844065254536904701, and 16852277187083699135348 for the practice test).
- 300 random small graphs verified against an independent Prim
  implementation, plus limit-size stress cases (50,000 vertices / 100,000
  edges, dense 390-vertex graph, 49,800-vertex chain, 39,600-vertex star,
  repeated weights 1–3, disconnected halves, zeros and giant weights) —
  all correct.
- Worst observed wall time on a limit-size case: ~0.34 s (caps are
  1.05–1.28 s per hidden test, Python start included).

## License

MIT — see [LICENSE](LICENSE).
