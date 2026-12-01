from collections import Counter
import sys

f = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
ids = [int(x) for x in open(f).read().split()]

c = Counter(ids)
ans = 1
for x, _ in c.most_common(3):
    ans *= x
print(ans)
