def es_buen_numero(n, lista):
    print(n,lista)
    for i in lista:
        if n%i==0:
            pass
        else:
            return False
    return True

print(es_buen_numero(6, [2,3]))
print(es_buen_numero(6, []))
print(es_buen_numero(8, [3, 4, 8]))
print(es_buen_numero(120, [2, 3, 4, 7]))
print(es_buen_numero(1, [2, 3, 4, 7]))