colores = []
for i in range(10):
    
    color = input("ingrese un color: ")

    colores.append({

        "nombre": color

    })

for color in colores:
    
    print("---------------")
    print("los colores son:", color["nombre"])
    print("---------------")
    print("")
buscar = input("ingresa el color a buscar: ")

encontrado = False

for color in colores:

    if buscar == color["nombre"]:
        print("--color encontrado--")
        print("")
        posicion = colores.index(color)
        print("--posicion encontrada--")
        print("")
        repite = color == color
        print("el color:", color, "esta repetido", repite)

        print("--------------")
        print("el color buscado es: ", buscar)
        print("--------------")
        print("la posicion es: ", posicion)

        encontrado = True

        break

if encontrado == False:

    print("posicion no encontrada")


