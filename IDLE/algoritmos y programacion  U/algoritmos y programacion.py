inicio = int(input("ingresa un valor: "))
fin = 1
salto = int(input("ingresa un numero para el salto: "))
actual = inicio
recorridos = []
print("inicio de cuenta regresiva -2:", inicio - salto)
while actual >= fin:
    recorridos.append(actual)
    if actual - salto >= fin:
        print(actual, end=" → ")
    else:
        print(actual, end="")
    actual -= salto
print("\n¡Lanzamiento!")
print("Números recorridos:", recorridos)
print("Cantidad de pasos:", len(recorridos))
x = int(input("ingresa otro valor para un adelanto del salto del resultado: "))
print("\nsegunda cuenta:", end=" ")
while x >= 0:
    print(x, end=" ")
    x -= 2
    print()




