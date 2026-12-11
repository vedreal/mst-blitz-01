#!/usr/bin/env python3
"""Entry for make.fun: Minimum Spanning Tree Blitz: Fastest Solver Wins.

Reads one undirected weighted graph from /input/<id>.in and writes the
total weight of a minimum spanning tree of the whole graph, or -1 when the
graph is not connected, to /output/<id>.out.

Kruskal's algorithm: sort the edges by weight once, then take an edge
whenever its ends lie in different components (union-find with path
halving and union by rank). The input is parsed with one C-level split
and map, and the find loop is inlined so the hot path has no function
calls. Weights run to 2**62 and the answer past 2**63, so Python ints
carry the sum exactly.
"""

import os


def main() -> None:
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        nums = list(map(int, f.read().split()))
    n, m = nums[0], nums[1]
    edges = [(nums[i + 2], nums[i], nums[i + 1])
             for i in range(2, 3 * m + 2, 3)]
    edges.sort()
    parent = list(range(n))
    rank = [0] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        ru = u
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        rv = v
        if ru != rv:
            if rank[ru] < rank[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            if rank[ru] == rank[rv]:
                rank[ru] += 1
            total += w
            taken += 1
            if taken == need:
                break
    out = "/output/" + name[:-3] + ".out"
    with open(out, "w", encoding="utf-8") as f:
        f.write(str(total if taken == need else -1) + "\n")


if __name__ == "__main__":
    main()
