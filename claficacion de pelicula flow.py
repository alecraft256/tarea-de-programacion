print("ingresa 3 calificaciones de 1 al 10 de puntaje de la pelicula flow")
op=0
pa=0
ce=0
while op<1:
    nota1=int(input("ingresa la primera clasificacion:"))
    if nota1>0 and nota1<=10:
        op=op+1  
while pa<1:
    nota2=int(input("ingresa la segunda clasificacion:"))
    if nota2>0 and nota2<=10:
        pa=pa+1
while ce<1:
    nota3=int(input("ingresa la ultima clasificacion:"))
    if nota3>0 and nota3<=10:
        ce=ce+1
total=nota1+nota2+nota3
promedio=total/3
print("el promedio de la pelicula flow seria:", promedio)