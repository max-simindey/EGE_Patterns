def f(x):
    for i in range(2, int(x**0.5)+1):
        if x%i==0:
            return [i]+f(x//i)
    return [x]
 
count = 0
for x in range(1_103_285_718, 1_200_000_000):
    d = f(x)
    if len(d) == 2:
        p1, p2 = d[0], d[1]
        if str(p1).count('16') == 1 and str(p2).count('16') == 1:
            print(x, min(d))
            count += 1
            if count == 5:
                break


# маска
from fnmatch import *
for x in range(0, 10**10, 1917): 
# Перебираем все числа от 0 с шагом 1917, будут получены числа кратные 1917
    if fnmatch(str(x), '3?12?14*5'):
    # Проверяем полученное число соответствию заданию
        print(x, x//1917)
