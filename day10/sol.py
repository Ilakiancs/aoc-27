import sys
from collections import deque

f = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
regions = open(f).read().strip().split("\n\n")

def bfs(g, s):
    d = {s: 0}
    q = deque([s])
    while q:
        r, c = q.popleft()
        for nr, nc in (r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1):
            if g[nr][nc] != "#" and (nr, nc) not in d:
                d[nr, nc] = d[r, c] + 1
                q.append((nr, nc))
    return d

# hungarian, n rows <= m cols
def assign(a):
    n, m = len(a), len(a[0])
    INF = float("inf")
    u, v = [0] * (n + 1), [0] * (m + 1)
    p, way = [0] * (m + 1), [0] * (m + 1)
    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        mn = [INF] * (m + 1)
        used = [False] * (m + 1)
        while True:
            used[j0] = True
            i0, delta, j1 = p[j0], INF, 0
            for j in range(1, m + 1):
                if not used[j]:
                    cur = a[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < mn[j]:
                        mn[j], way[j] = cur, j0
                    if mn[j] < delta:
                        delta, j1 = mn[j], j
            for j in range(m + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    mn[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while j0:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
    return -v[0]

ans = 1
for reg in regions:
    g = reg.split("\n")
    bots = [(r, c) for r, row in enumerate(g) for c, ch in enumerate(row) if ch == "@"]
    shel = [(r, c) for r, row in enumerate(g) for c, ch in enumerate(row) if ch == "S"]
    big = 10 ** 9
    a = []
    for b in bots:
        d = bfs(g, b)
        a.append([d.get(s, big) for s in shel])
    best = assign(a)
    ans *= best
print(ans)
