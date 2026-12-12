# решение работает для трех задач

f = 39 # результат для выигрыша

# x - куча
# h - текущий ход (1 - петя, 2 - ваня и тд)
def p(x, h=1, end=3):
    if h == end and x >= f: 
        return True
    elif x >= f and h < end:
        return False
    elif h == end and x < f:
        return False
    else:
        # здесь прописывать стратегии каждого
        # если h % 2 == 0 значит это ванин ход
        return p(x + 1, h + 1, end) or p(x * 3, h + 1, end) # ванин ход - выигрышный

for x in range(1, f):
    if p(x):
        print(x)
        break
