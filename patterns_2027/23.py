n = 100
f = 141

def proc(n, c):
    if n == f:
        return c + 1
    elif n > f:
        return c
    c = proc(n + 1, c)
    sn = str(n)
    if len(sn) >= 2 and int(sn[-1]) > int(sn[-2]):
        c = proc(int(sn[0:-2] + sn[-1] + sn[-2]), c)
    return c

print(proc(n, 0))
