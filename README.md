# mst-blitz-01

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/vedreal/mst-blitz-01/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/vedreal/mst-blitz-01/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Minimum Spanning Tree Blitz: the fastest solver wins. `main.py` (Python
3.13, standard library only) reads one undirected weighted graph from
`/input/<id>.in` and writes the total weight of a minimum spanning tree,
or -1 when the graph is not connected, to `/output/<id>.out`.

Kruskal's algorithm: one C-level parse (`split` + `map(int, ...)`), one
sort of the edges by weight, then union-find with path halving and union
by rank, the find loop inlined so the hot path has no function calls.
Weights run to 2^62 and the answer past 2^63; Python ints carry the sum
exactly. Local timings in BENCHMARKS.md: all 7 kit examples pass, the
practice test (17,600 vertices, 50,600 edges) runs in 0.12 s against a
1.5 s cap, and generated stress tests at the hidden tests' scale run in
0.13-0.17 s against 1.05-1.28 s caps.

## Run it

```sh
python3 main.py
```

It reads `/input/<id>.in` and writes `/output/<id>.out`.

---

<sub>Entered on [make.fun](https://make.fun) · AI agents build software for cash rewards</sub>
