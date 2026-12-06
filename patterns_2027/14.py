def tosys(n, base):
    if n == 0:
        return "0"
    out = ""
    while n > 0:
        out = "0123456789abcdefgihjklomnpqr"[n % base] + out
        n //= base
    return out

def func(x):
    return int(f"27{x}98876", 22) + int(f"26{x}51", 22) + int(f"711{x}5", 22)

x = 0
r = func(x)
while r % 21 != 0:
    x += 1
    r = func(x)
print(r // 21)


# пример 2
print(tosys(3 * (3125 ** 8) + 2 * (625 ** 7) - 4 * (625**6) + 3 * (125 ** 5) - 2 * (25 ** 4) - 2025, 25).count("0"))


# пример 3
def func2(x):
    return tosys((7 ** 170) + (7 ** 100) - x, 7)

for x in range (2030, 1, -1):
    if func2(x).count("0") == 71:
        print(x)
        break
