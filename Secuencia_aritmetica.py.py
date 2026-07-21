#Secuencia aritmetica

inicio = int(input("Ingresa primer termino: "))
diferencia = int(input("Ingresa diferencia: "))
limite = int(input("Ingresa limite: "))

num = inicio
while True:
    print(num, end = " ")
    num += diferencia
    if num > limite: 
        break

print ("\nSecuencia aritmetica desde ", inicio, "hasta", limite)

