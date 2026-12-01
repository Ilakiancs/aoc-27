from collections import Counter
import sys

f = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
ids = [int(x) for x in open(f).read().split()]

c = Counter(ids).most_common()

p1 = 1
for x, _ in c[:3]:
    p1 *= x
print(p1)

p2 = 1
for x, _ in c[-3:]:
    p2 *= x
print(p2)
