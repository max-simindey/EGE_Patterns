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
    first = True
    second = True

    for p1 in operate([7, s]):
        if sum(p1) >= f:
            first = False
            second = False
            break

        win = False
        win_first = False

        for v1 in operate(p1):
            if sum(v1) >= f:
                win = True
                win_first = True
                continue

            a = True
            for p2 in operate(v1):
                if sum(p2) >= f or not any(sum(v2) >= f for v2 in operate(p2)):
                    a = False
                    break

            if a:
                win = True

        if not win:
            second = False
        if not win_first:
            first = False

    if second and not first:
        print(s)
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
    if any(x >= f for x in operate(s)):
        continue

    first = True
    second = True

    for p1 in operate(s):
        a = False

        for v1 in operate(p1):
            if v1 >= f:
                a = True
                continue

            b = True

            for p2 in operate(v1):
                if p2 >= f or not any(x >= f for x in operate(p2)):
                    b = False
                    break

            if b:
                a = True

        if not a:
            second = False

        if not any(x >= f for x in operate(p1)):
            first = False

    if second and not first:
        print(s)
        exit()
