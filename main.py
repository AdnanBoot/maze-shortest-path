"""Fastest Python 3.13 maze shortest-path solver.

Reads the mazes of one test from the single file in the input directory
(MAKEFUN_INPUT_DIR, else /input) and writes one answer line per maze to
the matching file in the output directory (MAKEFUN_OUTPUT_DIR, else
/output): the fewest moves from S to E, or -1 when E cannot be reached.

Method: bidirectional breadth-first search, level by level, over a byte
grid padded with a one-cell wall border (so neighbour checks never need
a bounds test). Distances from S are stored positive and from E negative
in one flat list; the first meeting of the two frontiers is the shortest
path. Deterministic, standard library only.
"""

import os

WALL = 35  # ord('#')


def _solve_maze(rows):
    """Shortest S->E distance for one maze given as a list of byte rows."""
    c = len(rows[0])
    r = len(rows)
    w = c + 2
    n = w * (r + 2)
    grid = bytearray(b"#" * n)
    for i, row in enumerate(rows):
        base = (i + 1) * w + 1
        grid[base:base + c] = row
    s = grid.find(83)  # ord('S')
    e = grid.find(69)  # ord('E')
    if s + 1 == e or s - 1 == e or s + w == e or s - w == e:
        return 1

    dist = [0] * n
    dist[s] = 1
    dist[e] = -1
    front_s = [s]
    front_e = [e]
    ds = 1
    de = -1
    append = list.append
    wall = WALL
    g = grid
    d = dist
    while front_s and front_e:
        if len(front_s) <= len(front_e):
            nxt = []
            nds = ds + 1
            for u in front_s:
                v = u - w
                if g[v] != wall:
                    dv = d[v]
                    if dv == 0:
                        d[v] = nds
                        append(nxt, v)
                    elif dv < 0:
                        return ds - dv - 1
                v = u + w
                if g[v] != wall:
                    dv = d[v]
                    if dv == 0:
                        d[v] = nds
                        append(nxt, v)
                    elif dv < 0:
                        return ds - dv - 1
                v = u - 1
                if g[v] != wall:
                    dv = d[v]
                    if dv == 0:
                        d[v] = nds
                        append(nxt, v)
                    elif dv < 0:
                        return ds - dv - 1
                v = u + 1
                if g[v] != wall:
                    dv = d[v]
                    if dv == 0:
                        d[v] = nds
                        append(nxt, v)
                    elif dv < 0:
                        return ds - dv - 1
            front_s = nxt
            ds = nds
        else:
            nxt = []
            nde = de - 1
            for u in front_e:
                v = u - w
                if g[v] != wall:
                    dv = d[v]
                    if dv == 0:
                        d[v] = nde
                        append(nxt, v)
                    elif dv > 0:
                        return dv - de - 1
                v = u + w
                if g[v] != wall:
                    dv = d[v]
                    if dv == 0:
                        d[v] = nde
                        append(nxt, v)
                    elif dv > 0:
                        return dv - de - 1
                v = u - 1
                if g[v] != wall:
                    dv = d[v]
                    if dv == 0:
                        d[v] = nde
                        append(nxt, v)
                    elif dv > 0:
                        return dv - de - 1
                v = u + 1
                if g[v] != wall:
                    dv = d[v]
                    if dv == 0:
                        d[v] = nde
                        append(nxt, v)
                    elif dv > 0:
                        return dv - de - 1
            front_e = nxt
            de = nde
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    out_lines = []
    rows = []
    for line in data.split(b"\n"):
        if line:
            rows.append(line)
        elif rows:
            out_lines.append(str(_solve_maze(rows)))
            rows = []
    if rows:
        out_lines.append(str(_solve_maze(rows)))
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "wb") as f:
        f.write(("\n".join(out_lines) + "\n").encode())


if __name__ == "__main__":
    main()
