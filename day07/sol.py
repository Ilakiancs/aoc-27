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
