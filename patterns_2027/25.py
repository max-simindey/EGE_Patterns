# делители
def dels(n):
    ms = set()
    for i in range(1, int(n**0.5)+1):
        if n % i == 0:
            ms.add(i)
            ms.add(n//i)
    return ms

print(max([(i, len(dels(i))) for i in range(84052, 84131)], key=lambda x: x[1]))

# простые множители
def f(n):
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return [i] + f(n // i)
    return [n]

k = 0
for i in range(1825001, 99999999):
    m = max(f(i))
    if m < 25000 and m % 10 == 3:
        print(i)
        k += 1
        if k == 5:
            break

# маска
from fnmatch import *
for x in range(0, 10**10, 1917):
    if fnmatch(str(x), '3?12?14*5'):
        print(x, x//1917)
