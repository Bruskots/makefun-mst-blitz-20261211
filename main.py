"""Minimum Spanning Tree solver -- Kruskal with union-find.

Reads the graph from /input/<id>.in (the only file in /input) and writes
the total weight of a minimum spanning tree, or -1 when the graph is not
connected, to /output/<id>.out.

Input format: first line "n m", then m lines "u v w" (0-based vertices,
0 <= w < 2**62). The answer can exceed 2**63, so all arithmetic is exact
Python integer arithmetic -- no floats anywhere.

Speed notes (the contest is scored on CPU time, caps ~1.05-1.28 s per
hidden test including interpreter start):
  * one bulk read + C-level split/int conversion for parsing;
  * edges built with C-level zip over strided slices, sorted by weight
    with the C-level tuple sort;
  * union-find inlined in the main loop (path halving + union by size),
    no per-edge function calls;
  * the scan stops as soon as n-1 tree edges are found.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    names = os.listdir(INPUT_DIR)
    in_name = None
    for name in names:
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        in_name = names[0]
    case_id = in_name[:-3] if in_name.endswith(".in") else in_name

    with open(os.path.join(INPUT_DIR, in_name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        answer = 0
    elif m < n - 1:
        # A connected graph on n vertices needs at least n - 1 edges.
        answer = -1
    else:
        # nums layout: n, m, u0, v0, w0, u1, v1, w1, ...
        edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            if u == v:
                continue
            # find root of u, path halving
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            # find root of v, path halving
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                # union by size: attach smaller tree under larger
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        answer = total if taken == need else -1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, case_id + ".out"), "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
