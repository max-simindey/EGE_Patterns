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
        no_chance = False
        hundred_chance = True
        for gs in operate(ns):
            if sum(gs) >= f:
                no_chance = True
                break
            a = False
            for js in operate(gs):
                if sum(js) >= f:
                    a = True
                    break
            hundred_chance = a and hundred_chance
        if not no_chance and hundred_chance:
            print(s)
                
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
        no_chance = False
        hundred_chance = True
        for gs in operate(ns):
            if gs >= f:
                no_chance = True
                break
            a = False
            for js in operate(gs):
                if js >= f:
                    a = True
                    break
            hundred_chance = a and hundred_chance
        if not no_chance and hundred_chance:
            print(s)
