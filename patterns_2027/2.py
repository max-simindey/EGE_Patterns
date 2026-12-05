# ебанутое решение
# сами блять эту хуйню выводите

# a -> b    (not a) or (b)
# a ^ b     a and b
# a v b     a or b

from itertools import permutations, product

s = lambda a, b: ((not a) or b) # следовательно (стрелка эта мразотская)
func = lambda x, y, w, z: (s(x == (not y), not s(w, x)) or (not z)) # задаем функцию

qs = [ # таблица в формате ____F
    " 0100",
    "0  00",
    " 11 0"
]

for order in permutations("wyxz"):
    rows = [] # наборы подходящих строк параметров
    
    for q in qs:
        res = int(q[-1]) # результат
        args = [ # все возможные параметры (пропуски заменяются на 0/1)
            list(map(int, ''.join(x))) # переводим ["0", "1"] в [0, 1]
            for x in product(*[ # для " 01" сюда попадет *["01", "0", "1"]
                '01' if c == ' ' else c for c in q[:-1] # q[:-1] просто отсекает результат из таблицы
            ]) # юзаем продукт генератор
        ]

        good = [] # набор из подходящих строк параметров
        for a in args:
            if int(func(             # сверяем результат с подстановкой
                a[order.index("x")], # параметров в новом порядке
                a[order.index("y")],
                a[order.index("w")],
                a[order.index("z")]
            )) == res:
                good.append(a) # добавляем строку подходящих параметров в rows
        
        rows.append(good) # добавляем набор в список наборов

    if all(rows): # все наборы имеют хоть один подходящий параметр
        if any(len(set(map(tuple, r))) == len(qs) for r in product(*rows)):
            # существует такая комбинация наборов где
            # есть хотябы len(qs) (3) уникальных набора
            print(*order)

