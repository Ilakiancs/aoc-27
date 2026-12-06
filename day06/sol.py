import sys
from collections import defaultdict, deque

f = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
g = defaultdict(set)
for line in open(f).read().split():
    a, rest = line.split("-")
    for b in rest.split(","):
        g[a].add(b)
        g[b].add(a)

def bfs(s):
    d = {s: 0}
    q = deque([s])
    while q:
        x = q.popleft()
        for y in g[x]:
            if y not in d:
                d[y] = d[x] + 1
                q.append(y)
    return d

n = int(len(g) ** 0.5)
corners = [x for x in g if len(g[x]) == 2]
ds = [bfs(c) for c in corners]
# middle is n-1 away from every corner
print([x for x in g if all(d[x] == n - 1 for d in ds)][0])

# part 2 - lay out the grid using two adjacent corners
c0 = corners[0]
c1 = [c for c in corners if ds[0][c] == n - 1][0]
d0, d1 = ds[0], bfs(c1)
pos = {}
for x in g:
    c = (d0[x] - d1[x] + n - 1) // 2
    pos[x] = (d0[x] - c, c)

ex = len(sys.argv) > 2
want = {"1": (11, 20), "2": (10, 22), "3": (12, 20)} if ex else {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
q = "7" if ex else "2026"

def rot(p, k):
    x, y = p
    return [(x, y), (-y, x), (-x, -y), (y, -x), (y, x), (-x, y), (-y, -x), (x, -y)][k]

x0, y0 = pos["1"]
for k in range(8):
    for s in range(1, 100):
        def place(i):
            x, y = rot((pos[i][0] - x0, pos[i][1] - y0), k)
            return (want["1"][0] + s * x, want["1"][1] + s * y)
        if place("2") == want["2"] and place("3") == want["3"]:
            print("%d,%d" % place(q))
