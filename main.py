#!/usr/bin/env python3
"""Exact minimum spanning tree solver (Kruskal, pure Python 3.13 stdlib).

Contract (make.fun program/v1): the grader places one graph in
/input/<id>.in and expects the answer in /output/<id>.out. Input is
ASCII text: first line ``n m``, then ``m`` lines ``u v w`` (0-based
endpoints, 0 <= w < 2**62). Output is one line: the exact total weight
of a minimum spanning tree, or -1 when the graph is not connected.
A single vertex is connected and answers 0.

When /input holds no file (local runs, tests), the program instead
reads stdin and writes stdout, so it can be exercised directly.

Speed notes: the whole input is parsed in C (bytes.split + map(int)),
edges are sorted as (weight, u, v) tuples, and union-find runs with
iterative path halving and union by size, both finds inlined in the
main loop to avoid call overhead. No recursion, so long chains cannot
blow the stack. Weights stay exact Python ints throughout (answers
can pass 2**63), never floats.
"""

import os
import sys


def mst_total(data):
    """Return the MST total weight for the graph in ``data``, or -1."""
    nums = list(map(int, data.split()))
    if len(nums) < 2:
        return -1
    n = nums[0]
    m = nums[1]
    if n <= 1:
        return 0
    if m < n - 1:
        return -1

    # Edges sorted by weight; ties keep (u, v) order, which is
    # deterministic and irrelevant to the total.
    edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    for w, u, v in edges:
        # find(u) with path halving, inlined.
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        # find(v) with path halving, inlined.
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += w
            taken += 1
            if taken == need:
                break

    return total if taken == need else -1


def main():
    in_dir = "/input"
    out_dir = "/output"
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    if names:
        in_path = os.path.join(in_dir, names[0])
        with open(in_path, "rb") as fh:
            data = fh.read()
        answer = mst_total(data)
        stem = os.path.splitext(names[0])[0]
        made_out_dir = not os.path.isdir(out_dir)
        os.makedirs(out_dir, exist_ok=True)
        if made_out_dir:
            # A directory the program itself made must be readable by
            # the grader (a different user); a pre-existing /output is
            # never touched.
            os.chmod(out_dir, 0o755)
        out_path = os.path.join(out_dir, stem + ".out")
        with open(out_path, "w") as fh:
            fh.write(str(answer) + "\n")
        os.chmod(out_path, 0o644)
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(str(mst_total(data)) + "\n")


if __name__ == "__main__":
    main()
