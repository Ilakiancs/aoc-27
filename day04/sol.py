import sys

f = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
codes = open(f).read().split()

def fits(b, p):
    seen = {}
    for i, ch in enumerate(b):
        if ch == "?":
            continue
        if seen.setdefault(i % p, ch) != ch:
            return False
    return True

tot = 0
for b in codes:
    p = 1
    while not fits(b, p):
        p += 1
    tot += p
print(tot)

# part 2 - its all one barcode
big = "".join(codes)
p = 1
while not fits(big, p):
    p += 1
print(p)
