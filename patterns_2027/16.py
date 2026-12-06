import sys
sys.setrecursionlimit(1024 ** 3)
def f(n):
    return 1 if n == 1 else (n * f(n - 1))
print((f(3038) + 5 * f(3037)) // f(3036))
