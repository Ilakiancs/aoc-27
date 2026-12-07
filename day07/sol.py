import sys

f = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
rules = [line.split(" is ", 1) for line in open(f).read().strip().split("\n")]

# names can show up more than once and some point at junk, so just keep
# going over every rule until nothing new gets placed
pos = {}
changed = True
while changed:
    changed = False
    for n, r in rules:
        if n in pos:
            continue
        r = r.split()
        if r[0] == "at":
            pos[n] = tuple(map(int, r[1].split(",")))
        elif r[0] == "between":
            if r[1] in pos and r[3] in pos:
                a, b = pos[r[1]], pos[r[3]]
                pos[n] = ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)
        elif r[2] in pos:
            dx, dy = map(int, r[0].split(","))
            pos[n] = (pos[r[2]][0] + dx, pos[r[2]][1] + dy)
        changed |= n in pos

print("%d,%d" % pos["SHOVEL"])

# part 2 - X hangs off BJHC which is never given, but the other rules still
# pin it down. treat every rule as an equation and solve the whole thing
from fractions import Fraction as Fr

eqs = []
for n, r in rules:
    r = r.split()
    if r[0] == "at":
        eqs.append(({n: 1}, tuple(map(int, r[1].split(",")))))
    elif r[0] == "between":
        e = {n: 2}
        e[r[1]] = e.get(r[1], 0) - 1
        e[r[3]] = e.get(r[3], 0) - 1
        eqs.append((e, (0, 0)))
    else:
        dx, dy = map(int, r[0].split(","))
        eqs.append(({n: 1, r[2]: -1}, (dx, dy)))

# sol[v] = (e, c) means v = sum(a * w for w, a in e) + c
sol = {}
for e, c in eqs:
    e = {v: Fr(k) for v, k in e.items()}
    c = [Fr(c[0]), Fr(c[1])]
    for v in [v for v in e if v in sol]:
        k = e.pop(v)
        se, sc = sol[v]
        for w, a in se.items():
            e[w] = e.get(w, 0) + k * a
        c = [c[0] - k * sc[0], c[1] - k * sc[1]]
    e = {v: k for v, k in e.items() if k}
    if not e:
        continue
    v, k = e.popitem()
    row = {w: -a / k for w, a in e.items()}
    rc = (c[0] / k, c[1] / k)
    for u, (ue, uc) in sol.items():
        if v in ue:
            m = ue.pop(v)
            for w, a in row.items():
                ue[w] = ue.get(w, 0) + m * a
            sol[u] = ({w: a for w, a in ue.items() if a}, (uc[0] + m * rc[0], uc[1] + m * rc[1]))
    sol[v] = (row, rc)

if "X" in sol and not sol["X"][0]:
    print("%d,%d" % sol["X"][1])
