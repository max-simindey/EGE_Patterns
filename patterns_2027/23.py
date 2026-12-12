def p(n):
    if n == 25:
        return 1
    elif n > 25:
        return 0
    return p(n + 2) + p(n * 3)
print(p(1))
