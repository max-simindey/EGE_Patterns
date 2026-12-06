A = "λ" # просто
start = bin(2025)[2:]
world = list(f"{A}{start}{A}")
pos = len(start) + 1 # len(world) - 1
def q0(pos):
    if world[pos] == A:
        world[pos] = A
        q1(pos - 1) 
def q1(pos):
    if world[pos] == A:
        world[pos] = "1"
        q2(pos - 1)
    elif world[pos] == "0":
        world[pos] = "0"
        q1(pos - 1)
    elif world[pos] == "1":
        world[pos] = "1"
        q1(pos - 1)
def q2(pos):
    if world[pos] == A:
        world[pos] = A
        print(int("".join(world).replace(A,""), 2))
q0(pos)
