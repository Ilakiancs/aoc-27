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
