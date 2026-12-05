import sys

f = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
btns = open(f).read().replace("[", " ").replace("]", " ").split()

def press(x, b):
    s = str(x)
    if b == "oct":
        return int(oct(x)[2:])
    if b == "bksp":
        return int(s[:-1]) if len(s) > 1 else 0
    if b[0] == "*":
        return x * int(b[1:])
    if b[0] == "/":
        return x // int(b[1:])
    if "->" in b:
        a, c = b.split("->")
        return int(s.replace(a, c))
    return int(b) if x == 0 else int(s + b)

seen = {0}
cur = {0}
for _ in range(3):
    cur = {press(x, b) for x in cur for b in btns}
    seen |= cur
print(sum(seen))
