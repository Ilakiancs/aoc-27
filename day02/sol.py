import sys

f = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
prog = open(f).read().strip()

cols = "roygbv"

def step(pos, i):
    d = (i - pos) % 6
    return 6 if d == 0 else d

pos = 0
dist = 0
for ch in prog:
    i = cols.index(ch)
    dist += step(pos, i)
    pos = i
print(dist)

# part 2 - always pick whatever goes furthest
cnt = [prog.count(c) for c in cols]
pos = 0
dist = 0
for _ in range(len(prog)):
    best = max((i for i in range(6) if cnt[i]), key=lambda i: step(pos, i))
    dist += step(pos, best)
    cnt[best] -= 1
    pos = best
print(dist)
