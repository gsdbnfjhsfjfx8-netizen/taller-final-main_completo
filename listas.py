data_person = []

while True:

    nombre = input("Ingrese su nombre: ")
    apellido = input("Ingrese su apellido: ")
    edad = int(input("Ingrese su edad: "))

    data_person.append({
        "nombre": nombre,
        "apellido": apellido,
        "edad": edad
    })

    continuar = input("¿Desea agregar otra persona? si/no: ")
    if continuar == "si":
        continuar
    else:
        continuar == "no"
        break
   

for person in data_person:

    print("-------------------")
    print("Nombre:", person["nombre"])
    print("Apellido:", person["apellido"])
    print("Edad:", person["edad"])
