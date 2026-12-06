from itertools import product

alphabet = "АЕКНТЦ"

for i,v in enumerate(sorted(
        product(alphabet, repeat=5))):
    v = "".join(v)
    if v[0] not in "АЕК":
        if "Т" in v:
            if (i + 1) % 2 == 0:
                print(v, i + 1)
                break
