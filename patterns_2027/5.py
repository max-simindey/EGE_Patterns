# https://inf-ege.sdamgia.ru/problem?id=27375

r_min = 100
base = 3

# главное эту хуйню понять
def tosys(n, base):
    if n == 0:
        return "0"
    out = ""
    while n > 0: # пока n больше нуля
        out = "0123456789abcdef"[n % base] + out
        # остаток от деления на систему счисления добавляем в начало
        n = int(n / base) # делим целочисленно на систему счисления
    return out
# просто представь как это работает в десятичной системе
# и тоже самое но только кодом

def func(n):
    s = tosys(n, base)
    s += str(n % 3)
    return int(s, base)

n = 0
r = func(n)

while r < r_min:
    r = func(n)
    n += 1

print(r)
