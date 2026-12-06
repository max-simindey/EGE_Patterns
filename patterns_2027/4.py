# https://inf-ege.sdamgia.ru/problem?id=16380
# вспомогательная прога
# надо сократить и доработать
# впринципе решается и вручную

from itertools import product

exist = ["001", "01", "10"]
need = 4
dont_use = ["11", "111"]

while need:
    l = 1
    found = None
    while not found:
        for s in product("01", repeat=l):
            s = "".join(s)
            if s in dont_use:
                continue
            skip = False
            for i in exist:
                if i.startswith(s) or s.startswith(i):
                    skip = True
                    break
            if skip:
                continue
            found = s
            break
        l += 1
    print(found)
    exist.append(found)
    
    need -= 1
