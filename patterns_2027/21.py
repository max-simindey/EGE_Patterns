# решение работает для трех задач

f = 39 # результат для выигрыша

# x - куча
# h - текущий ход (1 - петя, 2 - ваня и тд)
def p(x, h=1, end=[3,5], win=0):
    if h in end and x >= f: 
        return True
    elif x >= f and h < end[-1]:
        return False
    elif h == end[-1] and x < f:
        return False
    else:
        # здесь прописывать стратегии каждого
        # если h % 2 == 0 значит это ванин ход
        if h % 2 == win:
            return p(x + 1, h + 1, end) or p(x * 3, h + 1, end) # ванин ход - выигрышный
        else:
            return p(x + 1, h + 1, end) and p(x * 3, h + 1, end) # петин ход - проигрышный в любом случае

for x in range(1, f):
    if p(x) and not p(x, end=[3]):
        print(x)
