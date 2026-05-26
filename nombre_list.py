frutas = []

for i in range(5):
    
    fruta = input ("ingrese una fruta: ")

    frutas.append ({
        "nombre": fruta
    })

for fruta in frutas:
    print ("------------------")
    print ("las frutas son: ",fruta["nombre"])
    print ("------------------")
print ("cantidad de frutas son: ", len(frutas))

buscar = input("ingrese el nombre de la fruta a buscar: ")

for fruta in frutas:
    if buscar == fruta["nombre"]:
        
        posicion = frutas.index(fruta)

        print ("fruta enocntrada")
        print ("posicion: ", posicion)
        
