def dels(n):
    ms = set()
    for i in range(1, int(n**0.5)+1):
        if n % i == 0:
            ms.add(i)
            ms.add(n//i)
    return ms

print(max([(i, len(dels(i))) for i in range(84052, 84131)], key=lambda x: x[1]))
    
