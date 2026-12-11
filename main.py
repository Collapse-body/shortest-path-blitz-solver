"""Exact shortest-path solver (Python 3.13, standard library only).

Entry for make.fun "Shortest Path Blitz: Fastest Solver Wins".

I/O (per the kit RULES.txt): the grader mounts one test at
/input/<id>.in and expects answers at /output/<id>.out. Standard input
is closed and standard output is not read there, so this program reads
the single .in file in /input when that directory exists, and otherwise
reads stdin / writes stdout (handy for local checks).

Input: N M Q, then M directed edges "u v w" (0 <= w <= 10**12), then
Q queries "s t". Output: Q lines, the exact least total weight of a
directed s->t path (arbitrary precision, may pass 2**53), or -1 when t
is unreachable. s == t answers 0.

Method:
  * Queries are grouped by source (repeated pairs and s == t are
    answered without any search), so each distinct source costs one
    single-source run, however many queries share it.
  * Each run is Dijkstra over the adjacency lists and stops as soon
    as every target asked from that source has been settled; targets
    never settled are unreachable (-1). Self-loops are dropped while
    parsing (non-negative weights: they can never shorten a path).
  * When every weight is small (<= 64, the many-ties shape), Dial's
    bucket variant is used instead: frontier nodes are bucketed by
    exact distance in a dict and only the distinct distances go
    through a heap, so the many equal distances cost no heap work.
  * One distance array is reused across sources; only the nodes a
    run actually reached are reset afterwards, which keeps the many
    small-source tests from paying O(N) per source.
"""

import os
import sys
from heapq import heappop, heappush

INF = 1 << 62  # above any real path: at most 24999 edges of 10**12


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return []
    n, m, q = nums[0], nums[1], nums[2]
    edge_end = 3 + 3 * m

    adj = [[] for _ in range(n)]
    if m:
        max_w = max(nums[5:edge_end:3])
        for u, v, w in zip(nums[3:edge_end:3], nums[4:edge_end:3],
                           nums[5:edge_end:3]):
            if u != v:
                adj[u].append((v, w))
    else:
        max_w = 0

    ans = [0] * q
    groups = {}
    qi = 0
    for s, t in zip(nums[edge_end::2], nums[edge_end + 1::2]):
        if s != t:
            try:
                groups[s].append((t, qi))
            except KeyError:
                groups[s] = [(t, qi)]
        qi += 1
    del nums

    dist = [INF] * n
    small_w = max_w <= 64

    for s, queries in groups.items():
        needed = {t for t, _ in queries}
        remaining = len(needed)
        visited = [s]
        dist[s] = 0
        if small_w:
            # Dial's algorithm: bucket frontier nodes by distance.
            buckets = {0: [s]}
            heap = [0]
            while heap:
                d = heappop(heap)
                bucket = buckets.get(d)
                if bucket is None:
                    continue
                i = 0
                while i < len(bucket):
                    u = bucket[i]
                    i += 1
                    if dist[u] != d:
                        continue
                    if u in needed:
                        remaining -= 1
                        if not remaining:
                            break
                    for v, w in adj[u]:
                        nd = d + w
                        if nd < dist[v]:
                            if dist[v] == INF:
                                visited.append(v)
                            dist[v] = nd
                            b = buckets.get(nd)
                            if b is None:
                                buckets[nd] = [v]
                                heappush(heap, nd)
                            else:
                                b.append(v)
                del buckets[d]
                if not remaining:
                    break
        else:
            heap = [(0, s)]
            push = heappush
            pop = heappop
            while heap:
                d, u = pop(heap)
                if d != dist[u]:
                    continue
                if u in needed:
                    remaining -= 1
                    if not remaining:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        if dist[v] == INF:
                            visited.append(v)
                        dist[v] = nd
                        push(heap, (nd, v))
        for t, qi in queries:
            d = dist[t]
            ans[qi] = d if d != INF else -1
        for u in visited:
            dist[u] = INF
    return ans


def main():
    in_dir = "/input"
    out_dir = "/output"
    if os.path.isdir(in_dir):
        names = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
        os.makedirs(out_dir, exist_ok=True)
        for name in names:
            with open(os.path.join(in_dir, name), "rb") as fh:
                data = fh.read()
            answers = solve(data)
            stem = name[:-len(".in")]
            with open(os.path.join(out_dir, stem + ".out"), "w") as fh:
                fh.write("\n".join(map(str, answers)))
                if answers:
                    fh.write("\n")
    else:
        answers = solve(sys.stdin.buffer.read())
        sys.stdout.write("\n".join(map(str, answers)))
        if answers:
            sys.stdout.write("\n")


if __name__ == "__main__":
    main()
