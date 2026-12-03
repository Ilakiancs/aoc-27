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
