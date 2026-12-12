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
