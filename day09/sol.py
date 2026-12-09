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

# part 2 - one big loop through everything. work with the links between
# cells instead: each cell needs exactly 2, and a loop can't close early
sys.setrecursionlimit(100000)

class Bad(Exception):
    pass

N = H * W
cells = [i for i in range(N) if g[i // W][i % W] != "#"]
total = len(cells)
adj = [[] for _ in range(N)]
E0 = [0] * (2 * N)
ends = {}
for i in cells:
    r, c = divmod(i, W)
    for d, (dr, dc) in enumerate(dirs):
        rr, cc = r + dr, c + dc
        if 0 <= rr < H and 0 <= cc < W and g[rr][cc] != "#":
            j = rr * W + cc
            e = [2 * j + 1, 2 * i, 2 * i + 1, 2 * j][d]
            adj[i].append((d, e, j))
            E0[e] = -1
            ends[e] = (i, j)

def between(a, b):
    k = b - a
    if k == 1: return 2 * a
    if k == -1: return 2 * b
    if k == W: return 2 * a + 1
    if k == -W: return 2 * b + 1

def deg(E, i):
    return sum(E[e] == 1 for _, e, _ in adj[i])

def put(st, e, v, q):
    E, oth, sz = st
    if E[e] != -1:
        if E[e] != v:
            raise Bad
        return
    a, b = ends[e]
    if v == 1:
        if deg(E, a) == 2 or deg(E, b) == 2:
            raise Bad
        E[e] = 1
        q += [a, b]
        ea, eb = oth[a], oth[b]
        if ea == b:
            if sz[a] != total:
                raise Bad
            return
        s = sz[a] + sz[b]
        oth[ea], oth[eb] = eb, ea
        sz[ea] = sz[eb] = s
        e2 = between(ea, eb)
        if e2 is not None and E[e2] == -1 and s < total:
            put(st, e2, 0, q)
    else:
        E[e] = 0
        q += [a, b]

def run(st, q):
    E = st[0]
    while q:
        i = q.pop()
        on = [e for _, e, _ in adj[i] if E[e] == 1]
        unk = [e for _, e, _ in adj[i] if E[e] == -1]
        if len(on) > 2 or len(on) + len(unk) < 2:
            raise Bad
        if unk and len(on) == 2:
            for e in unk:
                put(st, e, 0, q)
        elif unk and len(on) + len(unk) == 2:
            for e in unk:
                put(st, e, 1, q)

def solve(st):
    E = st[0]
    best = None
    for i in cells:
        u = [e for _, e, _ in adj[i] if E[e] == -1]
        if u and (best is None or len(u) < len(best)):
            best = u
            if len(u) == 1:
                break
    if best is None:
        return st
    for v in (1, 0):
        s2 = (E[:], st[1][:], st[2][:])
        try:
            put(s2, best[0], v, q := [])
            run(s2, q)
        except Bad:
            continue
        res = solve(s2)
        if res:
            return res

st = (E0, list(range(N)), [1] * N)
q = []
for i in cells:
    ch = g[i // W][i % W]
    if ch != ".":
        have = {d: e for d, e, _ in adj[i]}
        for d in range(4):
            if conn[ch][d] and d not in have:
                raise Bad
            if d in have:
                put(st, have[d], conn[ch][d], q)
    q.append(i)
run(st, q)
E = solve(st)[0]

shape = {v: k for k, v in conn.items()}
tot = 0
for i in cells:
    r, c = divmod(i, W)
    have = {d: E[e] for d, e, _ in adj[i]}
    t = shape[tuple(have.get(d, 0) for d in range(4))]
    tot += cost[t] * (1 + r + 1000 * c)
print(tot)
