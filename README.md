# mst-blitz-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Mitselwixel/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Mitselwixel/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

An exact minimum spanning tree solver in pure Python 3.13 (standard
library only), built for speed. Kruskal's algorithm with fast I/O
(whole-input `bytes.split` + `map(int, ...)`), edges sorted as
`(weight, u, v)` tuples, and union-find with iterative path halving
and union by size, both finds inlined in the main loop. Exact Python
integers throughout, so weights up to 2^62 - 1 and totals past 2^63
are handled precisely; loops and parallel edges are skipped or
handled naturally, and a disconnected graph (including a vertex on
no edge) answers -1. A single vertex answers 0.

The program reads the graph from `/input/<id>.in` and writes its one
line answer to `/output/<id>.out`. With no file in `/input` it
instead reads stdin and writes stdout, so it can be run directly.

## Run it

```sh
python3 main.py
```

```sh
printf '4 5\n0 1 1\n1 2 2\n2 3 3\n0 3 10\n1 3 4\n' | python3 main.py
# 6
```

Local checks: all 7 public examples from the bounty kit pass, plus
stress tests modelled on the hidden suite (dense 390-vertex /
77,865-edge graph, 49,800-vertex chain, 39,600-vertex star,
27,720-vertex repeated-weights graph, disconnected graphs, loops
and repeated edges, zero and near-2^62 weights) cross-checked
against an independent Prim oracle. Full-process time on the
largest local cases is 0.13–0.19 s, inside the 1.05–1.28 s caps.

---

<sub>Entered on [make.fun](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
