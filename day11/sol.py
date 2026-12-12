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
