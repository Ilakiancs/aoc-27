import sys

f = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
lines = [l.split(": ")[1] for l in open(f).read().strip().split("\n")]
s = lines[0]
start, ln = int(lines[1]), int(lines[2])

n = 1
while len(s) < start - 1 + ln:
    s += s[n - 1:2 * n - 1][::-1]
    n += 1
print(s[start - 1:start - 1 + ln])

# part 2 - way too long to build, so work backwards. step n's block starts
# at len(seed) + n*(n-1)/2 and letter i of it came from index 2n-2-i
from math import isqrt

seed = lines[0]
L = len(seed)

def at(p):
    while p >= L:
        n = (1 + isqrt(1 + 8 * (p - L))) // 2
        while L + n * (n - 1) // 2 > p:
            n -= 1
        while L + n * (n + 1) // 2 <= p:
            n += 1
        p = 2 * n - 2 - (p - L - n * (n - 1) // 2)
    return seed[p]

start += 100000000000000
print("".join(at(start - 1 + i) for i in range(ln)))
