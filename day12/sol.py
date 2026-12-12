import sys, heapq
from collections import deque

f = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
rooms = {}
for blk in open(f).read().strip().split("Room ")[1:]:
    lines = [l for l in blk.split("\n")[1:] if l.strip()]
    k = len(lines) // 2
    rooms[blk[1]] = (lines[:k], lines[k:])

n = len(rooms["T"][0])
m = n // 2
INF = float("inf")
ports = [(0, m), (m, n - 1), (n - 1, m), (m, 0)]  # n e s w
step = {0: (-1, 0, 2), 1: (0, 1, 3), 2: (1, 0, 0), 3: (0, -1, 1)}

def bfs(g, s):
    d = {s: 0}
    q = deque([s])
    while q:
        r, c = q.popleft()
        for nr, nc in (r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1):
            if 0 <= nr < n and 0 <= nc < n and g[nr][nc] == "." and (nr, nc) not in d:
                d[nr, nc] = d[r, c] + 1
                q.append((nr, nc))
    return d

# every block only gets crossed at its middle doors, so treat a big block like
# a room: door to door dists, plus from the whole west side / to the whole east side
# info[x] = (door dists, west side -> door, door -> east side, west side -> east side)
info = {}
for x, (_, mz) in rooms.items():
    d = [[bfs(mz, p).get(q, INF) for q in ports] for p in ports]
    info[x] = (d, d[3][:], [d[i][1] for i in range(4)], d[3][1])

def dijkstra(rec, info, srcs):
    seen = {}
    pq = list(srcs)
    heapq.heapify(pq)
    while pq:
        dd, i, j, p = heapq.heappop(pq)
        if (i, j, p) in seen:
            continue
        seen[i, j, p] = dd
        d = info[rec[i][j]][0]
        for q in range(4):
            if d[p][q] < INF and (i, j, q) not in seen:
                heapq.heappush(pq, (dd + d[p][q], i, j, q))
        di, dj, np_ = step[p]
        ni, nj = i + di, j + dj
        if 0 <= ni < n and 0 <= nj < n and (ni, nj, np_) not in seen:
            heapq.heappush(pq, (dd + 1, ni, nj, np_))
    return seen

def grow(info):
    new = {}
    for x, (rec, _) in rooms.items():
        doors = [(i, j, p) for p, (i, j) in enumerate(ports)]

        def east(seen):
            best = INF
            for i in range(n):
                for p in range(4):
                    if (i, n - 1, p) in seen:
                        best = min(best, seen[i, n - 1, p] + info[rec[i][n - 1]][2][p])
            return best

        d, ea = [], []
        for i, j, p in doors:
            seen = dijkstra(rec, info, [(0, i, j, p)])
            d.append([seen.get(q, INF) for q in doors])
            ea.append(east(seen))
        srcs = [(info[rec[i][0]][1][p], i, 0, p) for i in range(n) for p in range(4) if info[rec[i][0]][1][p] < INF]
        seen = dijkstra(rec, info, srcs)
        new[x] = (d, [seen.get(q, INF) for q in doors], ea, east(seen))
    return new

for _ in range(9):
    info = grow(info)
print(info["T"][3])
