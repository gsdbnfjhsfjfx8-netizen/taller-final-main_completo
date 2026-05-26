n = int(input("Ingrese un número entero positivo: "))

contador = 0
suma = 0

print("Números pares:")

for i in range(2, n + 1, 2):
    print(i)
    contador += 1
    suma += i

print("Cantidad:", contador)
print("Suma:", suma)
