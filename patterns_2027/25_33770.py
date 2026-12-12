for n in range(106000000, 107000001, 2):
    c = 0
    m = set()
    for i in range(1, int(n ** 0.5) + 1):
        if n % i == 0:
            if i % 2 == 0:
                m.add(i)
                c += 1
            if (n // i) % 2 == 0:
                m.add(n // i)
                c += 1
            if c > 3:
                break
    if c == 3:
        print(n)
