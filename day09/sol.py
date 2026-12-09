import sys

f = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
g = open(f).read().split()
H, W = len(g), len(g[0])

# up right down left
conn = {"|": (1, 0, 1, 0), "-": (0, 1, 0, 1), "F": (0, 1, 1, 0),
        "7": (0, 0, 1, 1), "L": (1, 1, 0, 0), "J": (1, 0, 0, 1)}
cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]

opts = {}
for r in range(H):
    for c in range(W):
        ch = g[r][c]
        if ch == ".":
            opts[r, c] = set(conn)
        elif ch != "#":
            opts[r, c] = {ch}

changed = True
while changed:
    changed = False
    for (r, c), s in opts.items():
        keep = set()
        for t in s:
            ok = True
            for d, (dr, dc) in enumerate(dirs):
                n = opts.get((r + dr, c + dc))
                want = conn[t][d]
                if n is None:
                    if want:
                        ok = False
                elif not any(conn[u][(d + 2) % 4] == want for u in n):
                    ok = False
            if ok:
                keep.add(t)
        if keep != s:
            opts[r, c] = keep
            changed = True

print(sum(cost[min(s)] * (1 + r + 1000 * c) for (r, c), s in opts.items() if len(s) == 1))
