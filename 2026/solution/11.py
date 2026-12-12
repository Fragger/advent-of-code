import sys

with open(sys.argv[1] if len(sys.argv) > 1 else "../input/11") as f:
    insts = f.read().splitlines()


acc = 2026
for inst in insts:
    eq = inst[6:]
    if "if" in eq:
        eq, cond = eq.split(" if ")
        if cond[4] == ">":
            if acc <= int(cond[6:]):
                continue
        else:
            if acc >= int(cond[6:]):
                continue
    if eq.startswith("acc"):
        acc += int(eq[6:])
    else:
        acc = int(eq[:-6]) - acc
print(acc)

acc = [(2026, 2026)]
for inst in reversed(insts):
    eq = inst[6:]
    cond = None
    if "if" in eq:
        eq, cond = eq.split(" if ")
    if eq.startswith("acc"):
        num = int(eq[6:])
        prevacc = [(locid[0] - num, locid[1] - num) for locid in acc]
    else:
        num = int(eq[:-6])
        prevacc = [(num - locid[1], num - locid[0]) for locid in acc]
    if cond:
        comp, cond = cond[4], int(cond[6:])
        newacc = []
        for locid, prevlocid in zip(acc, prevacc):
            if comp == ">":
                if prevlocid[1] > cond:
                    newacc.append((max(prevlocid[0], cond + 1), prevlocid[1]))
                if locid[0] <= cond:
                    newacc.append((locid[0], min(locid[1], cond)))
            else:
                if prevlocid[0] < cond:
                    newacc.append((prevlocid[0], min(prevlocid[1], cond - 1)))
                if locid[1] >= cond:
                    newacc.append((max(locid[0], cond), locid[1]))
        prevacc = newacc
    prevacc.sort()
    acc = [prevacc[0]]
    for prevlocid in prevacc[1:]:
        if acc[-1][1] + 1 == prevlocid[0]:
            acc[-1] = acc[-1][0], prevlocid[1]
        else:
            acc.append(prevlocid)

print(sum(locid[1] + 1 - locid[0] for locid in acc))
