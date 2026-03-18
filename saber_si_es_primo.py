def es_primo(x):
    jk=0
    for i in range(1,x+1):
        if x%i==0:
            jk=jk+1
    if jk==2:
        return True
    else:
        return False 

a=int(input("ingresa un numero positivo:"))
print(es_primo(a))