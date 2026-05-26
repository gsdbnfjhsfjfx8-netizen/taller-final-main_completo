equipos = [

    {
        "nombre": "iPhone 15",
        "marca": "Apple",
        "descuento": 0.0,
        "precio": 999000,
        "stock": 50
    },

    {
        "nombre": "Samsung Galaxy S24",
        "marca": "Samsung",
        "descuento": 0.0,
        "precio": 899000,
        "stock": 30
    },

    {
        "nombre": "MacBook Pro",
        "marca": "Apple",
        "descuento": 0.20,
        "precio": 1999900,
        "stock": 20
    },

    {
        "nombre": "PlayStation 5",
        "marca": "Sony",
        "descuento": 0.20,
        "precio": 3500000,
        "stock": 12
    }

]


def mostrar_inventario():

    print("\n======= INVENTARIO =======")

    if len(equipos) == 0:
        print("No hay equipos registrados.")
        return

    for posicion, equipo in enumerate(equipos):

        print(f"""
POSICION: {posicion}

Nombre: {equipo["nombre"]}
Marca: {equipo["marca"]}
Precio: ${equipo["precio"]}
Descuento: {equipo["descuento"] * 100}%
Stock: {equipo["stock"]}
----------------------------
""")


def agregar_equipo():

    try:

        nombre = input("Ingrese el nombre: ").strip()
        marca = input("Ingrese la marca: ").strip()

        precio = float(input("Ingrese el precio: "))
        descuento = float(input("Ingrese el descuento: "))
        stock = int(input("Ingrese el stock: "))

        # AND
        if precio > 0 and stock > 0:

            equipo = {
                "nombre": nombre,
                "marca": marca,
                "descuento": descuento,
                "precio": precio,
                "stock": stock
            }

            equipos.append(equipo)

            print("\nEquipo agregado exitosamente.")

        else:
            print("\nEl precio y stock deben ser mayores a 0.")

    except ValueError:
        print("\nERROR: ingresó un valor incorrecto.")


def buscar_equipo():

    buscar = input(
        "\nIngrese el nombre o marca del equipo: "
    ).lower()

    encontrado = False

    for equipo in equipos:

        # OR
        if (buscar == equipo["nombre"].lower()
                or buscar == equipo["marca"].lower()):

            encontrado = True

            print(f"""
Equipo encontrado:

Nombre: {equipo["nombre"]}
Marca: {equipo["marca"]}
Precio: ${equipo["precio"]}
Stock: {equipo["stock"]}
""")


    # NOT
    if not encontrado:
        print("\nEquipo no encontrado.")


def calcular_descuento():

    nombre = input(
        "\nIngrese el nombre del equipo: "
    ).lower()

    for equipo in equipos:

        if equipo["nombre"].lower() == nombre:

            precio = equipo["precio"]
            descuento = equipo["descuento"]

            precio_final = precio - (precio * descuento)

            print(f"""
======= FACTURA =======

Equipo: {equipo["nombre"]}

Precio original: ${precio}

Descuento: {descuento * 100}%

Precio final: ${precio_final}

=======================
""")

            break

    else:
        print("\nNo existe ese equipo.")


def eliminar_equipo():

    nombre = input(
        "\nIngrese el nombre del equipo a eliminar: "
    ).lower()

    for equipo in equipos:

        if equipo["nombre"].lower() == nombre:

            posicion = equipos.index(equipo)

            # INDEX
            print(f"\nPosición encontrada: {posicion}")

            # POP
            eliminado = equipos.pop(posicion)

            print(
                f"\nEquipo eliminado: {eliminado['nombre']}"
            )

            break

    else:
        print("\nEquipo no encontrado.")


def equipos_caros():

    print("\n=== EQUIPOS PREMIUM ===")

    for equipo in equipos:

        # AND / OR
        if (
            equipo["precio"] >= 1000000
            and equipo["stock"] > 0
        ) or equipo["descuento"] >= 0.20:

            print(f"""
Nombre: {equipo["nombre"]}
Precio: ${equipo["precio"]}
Descuento: {equipo["descuento"] * 100}%
""")


def interfaz():

    while True:

        try:

            print("""
======== TECNOLOGY ========

1. Agregar equipo
2. Mostrar inventario
3. Buscar equipo
4. Calcular descuento
5. Eliminar equipo
6. Ver equipos premium
7. Salir

===========================
""")

            opcion = int(input("Ingrese una opción: "))

            match opcion:

                case 1:
                    agregar_equipo()

                case 2:
                    mostrar_inventario()

                case 3:
                    buscar_equipo()

                case 4:
                    calcular_descuento()

                case 5:
                    eliminar_equipo()

                case 6:
                    equipos_caros()

                case 7:
                    print("\nSaliendo del sistema...")
                    break

                case _:
                    print("\nOpción inválida.")

        except ValueError:
            print("\nDebe ingresar números válidos.")


if __name__ == "__main__":
    interfaz()

