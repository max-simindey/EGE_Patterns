# две кучи
f = 77
def operate(ns):
    for i in range(1, 5):
        s = ns.copy()
        if i == 1:
            s[0] *= 2
        elif i == 2:
            s[0] += 1
        elif i == 3:
            s[1] *= 2
        else:
            s[1] += 1
        yield s
for s in range(1, 70):
    for ns in operate([7, s]):
        if sum(ns) >= f:
            continue
        for gs in operate(ns):
            if sum(gs) >= f:
                print(s, gs)
                exit()

# одна куча
f = 68
def operate(ns):
    for i in range(1, 4):
        s = ns
        if i == 3:
            s *= 5
        else:
            s += 1 if i == 1 else 4
        yield s
for s in range(1, f):
    for ns in operate(s):
        if ns >= f:
            continue
        for gs in operate(ns):
            if gs >= f:
                print(s)
                exit()
