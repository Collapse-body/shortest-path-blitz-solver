# Shortest Path Blitz — Exact Solver

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Collapse-body/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Collapse-body/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the [make.fun bounty "Shortest Path Blitz: Fastest Solver Wins"](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
($2, 3 places paid, ends 2026-12-12 23:00 UTC).

## What it does

`main.py` (Python 3.13, standard library only) answers exact directed
shortest-path queries on a sparse graph with non-negative integer
weights up to 10^12 (answers may pass 2^53; Python integers keep them
exact, unreachable targets answer -1, `s == t` answers 0). The grader
mounts one test at `/input/<id>.in` and the program writes one answer
per query to `/output/<id>.out`; run locally without `/input` it reads
stdin and writes stdout.

- Queries are grouped by source, so each distinct source costs one
  single-source run however many queries share it.
- Each run is Dijkstra over adjacency lists, stopping as soon as every
  target asked from that source is settled; self-loops are dropped
  while parsing (they can never shorten a path).
- When every weight is at most 64, Dial's bucket variant buckets
  frontier nodes by exact distance and only distinct distances go
  through a heap.
- One distance array is reused across sources; only reached nodes are
  reset, so many-small-source tests pay no O(N) per source.

## Local check

```sh
python3 main.py < input.in
```

Verified against the kit's four public examples (all pass, twice;
the 13,003-node practice test takes about 0.2 s locally including
interpreter start), 1,200 random small cases checked against
Bellman-Ford (zero weights, parallel edges, self-loops, weights up to
10^12, repeated queries), and stress shapes mirroring the hidden
tests in the kit rules (20k chain with weights near 10^12, many-ties
0/1/2 weights, sparse 15k graph, 15k fan-out, many small sources,
50,000 repeated-pair queries, no edges, road grid) — each well under
its time cap locally.

## License

MIT — see [LICENSE](LICENSE).
