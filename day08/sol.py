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
