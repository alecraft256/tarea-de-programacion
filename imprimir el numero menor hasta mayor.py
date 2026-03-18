menor=int(input("ingresa un numero entero (valor menor)"))
mayor=int(input("ingresa un numero entero (valor mayor)"))
for i in range(menor,mayor+1):
    if i%2==0:
        print(i, "es par")
    else:
        print(i, "es impar")