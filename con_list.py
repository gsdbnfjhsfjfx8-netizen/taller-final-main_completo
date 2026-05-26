data_person = []

nombre = input("ingrese su nombre:")
apellido = input ("ingrese su apellido:")
edad = int(input("ingrese su edad:"))

data_person.append({
    "nombre": nombre,
    "apellido": apellido,
    "edad": edad
})

for person in data_person:
    print ("su nombre es:", person["nombre"])
    print ("su apellido es:", person["apellido"])
    print ("su edad es:", person["edad"])