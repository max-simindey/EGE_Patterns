# ненавижу это
def func(x,a):
    return (a != 0 and x % a == 0) or ((not (70 <= x <= 90)) or (not (x % 22 == 0)))
for a in reversed(range(0, 999)):
    if all(func(x, a) for x in range(0, 999)):
        print(a)
        break
