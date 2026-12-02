import sys

f = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
prog = open(f).read().strip()

cols = "roygbv"
pos = 0
dist = 0
for ch in prog:
    i = cols.index(ch)
    d = (i - pos) % 6
    if d == 0:
        d = 6
    dist += d
    pos = i
print(dist)
