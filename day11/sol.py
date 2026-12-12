import sys

f = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
lines = open(f).read().strip().split("\n")

def run(acc):
    for line in lines:
        ins, _, cond = line.partition(" if ")
        if cond:
            op, y = cond.split()[1:]
            if op == "<" and not acc < int(y) or op == ">" and not acc > int(y):
                continue
        rhs = ins.split(" = ")[1].split()
        if rhs[0] == "acc":
            acc += int(rhs[2])
        else:
            acc = int(rhs[0]) - acc
    return acc

print(run(2026))

# part 2 - go backwards from 2026 keeping a list of [lo, hi] ranges
INF = 10 ** 30

def merge(rs):
    rs.sort()
    out = []
    for lo, hi in rs:
        if out and lo <= out[-1][1] + 1:
            out[-1][1] = max(out[-1][1], hi)
        else:
            out.append([lo, hi])
    return out

def inv(target):
    s = [[target, target]]
    for line in reversed(lines):
        ins, _, cond = line.partition(" if ")
        lo, hi = -INF, INF
        if cond:
            op, y = cond.split()[1:]
            if op == "<":
                hi = int(y) - 1
            else:
                lo = int(y) + 1
        rhs = ins.split(" = ")[1].split()
        ns = []
        for a, b in s:
            if rhs[0] == "acc":
                x = int(rhs[2])
                a2, b2 = a - x, b - x
            else:
                x = int(rhs[0])
                a2, b2 = x - b, x - a
            a2, b2 = max(a2, lo), min(b2, hi)
            if a2 <= b2:
                ns.append([a2, b2])
            # values where the condition is false pass through unchanged
            if cond:
                if lo > -INF and a < lo:
                    ns.append([a, min(b, lo - 1)])
                if hi < INF and b > hi:
                    ns.append([max(a, hi + 1), b])
        s = merge(ns)
    return s

rs = inv(2026)
print(sum(hi - lo + 1 for lo, hi in rs))
