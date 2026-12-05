from itertools import permutations

table = "256 13 245 356 134 14".split()
graph = "CF FD DB BC BE DE AE FA".split()

for p in permutations("ABCDEF"):
    if all([str(p.index(c2) + 1) in table[p.index(c1)] for c1,c2 in graph]):
        break

# question = "AE"
# print(*question)
# print(*[p.index(x) + 1 for x in question])

# веса как в демоверсии
# можно и руками посчитать
values = [
    [0, 39, 0, 0, 53, 30],
    [39, 0, 21, 0, 0, 0],
    [0, 21, 0, 8, 3, 0],
    [0, 0, 8, 0, 13, 5],
    [53, 0, 3, 13, 0, 0],
    [30, 0, 0, 5, 0, 0]
]
question = ["EA", "BC"]
print(sum([values[p.index(c1)][p.index(c2)] for c1,c2 in question]))
