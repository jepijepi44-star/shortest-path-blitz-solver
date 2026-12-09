# shortest-path-blitz-solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/jepijepi44-star/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/jepijepi44-star/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fast exact single-source shortest path solver for large sparse directed graphs with non-negative integer edge weights, in pure Python 3.13 (stdlib only), built for make.fun's "Shortest Path Blitz: Fastest Solver Wins" bounty.

## Run it

```sh
python3 main.py
```

`main.py` reads one case from `<input>/<id>.in` and writes one line per query to `<output>/<id>.out`: the least total weight from `s` to `t`, or `-1` if unreachable. The harness tells it where those directories are through `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` (host paths on the process driver, `/input` and `/output` in a container); it falls back to `/input` and `/output` when unset, and to stdin/stdout when there is no input directory.

## How it works

- **One search per distinct source, never per query.** Queries are grouped by source; each source runs a single Dijkstra that stops the moment its last target is settled. Repeated pairs are answered from the same search.
- **Heap Dijkstra for general weights.** Binary heap (`heapq`), exact Python integers (answers pass 2^53), early stop, fresh distance lists per source.
- **Dial's bucket Dijkstra for small weights.** When the largest edge weight is at most 4096, relaxations go into buckets keyed by exact distance, with the heap ordering only distinct distances — one heap operation per distinct distance instead of one per relaxation. This is what makes the many-ties test (weights 0, 1, 2) cheap.
- **Zero-edge fast path.** With no edges at all, every query is answered at once: `0` when `s == t`, `-1` otherwise.

## Test numbers (local, Python 3.13)

- Official `grade-local --driver process`: **100/100 points, 4/4 dev examples passed** (ex1-brief, ex2-edges, ex3-single, p1-practice), L1 regrade reproduced byte for byte.
- Practice test (13,003 nodes, 27,207 edges, 10,000 queries, 3 sources): **~0.11 s wall including Python startup** on this VM (best of 5).
- Random small graphs vs brute-force Bellman-Ford: **600 trials, 0 mismatches** (heap path) and **800 trials, 0 mismatches** (Dial path, weights 0..4096), covering zero-weight cycles, self-loops, parallel edges, `s == t`, and unreachable targets.
- Same-machine synthetic hidden-like suite (best of 5, 11 tests): total **0.98 s** vs **1.03 s** for a plain reference-style Dijkstra (fresh dist lists, per-source heap, early stop); Dial's is ~23% faster than the reference on the many-ties test (0.086 s vs 0.111 s) and the repeated-pairs test is ~8% faster.

---

<sub>Entered on [make.fun](https://make.fun/?ref=andika-pratama&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
