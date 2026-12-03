import sys

f = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
g = open(f).read().split()
R, C = len(g), len(g[0])

n = 0
for r in range(R):
    for c in range(C):
        if g[r][c] != "#":
            continue
        k = 1
        while r + k < R and c + k < C:
            if g[r][c+k] == "#" and g[r+k][c] == "#" and g[r+k][c+k] == "#":
                n += 1
            k += 1
print(n)

# part 2 - any rotation
trees = [(r, c) for r in range(R) for c in range(C) if g[r][c] == "#"]
s = set(trees)
n = 0
for r, c in trees:
    for r2, c2 in trees:
        a, b = r2 - r, c2 - c
        # only count side vectors pointing one way so each square shows up once
        if a <= 0 or b < 0:
            continue
        if (r - b, c + a) in s and (r2 - b, c2 + a) in s:
            n += 1
print(n)
