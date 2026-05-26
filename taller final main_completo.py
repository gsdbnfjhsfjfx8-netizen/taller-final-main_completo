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
        "nombre": "Dell XPS 13",
        "marca": "Dell",
        "descuento": 0.10,
        "precio": 1229900,
        "stock": 15
    },

    {
        "nombre": "PlayStation 5",
        "marca": "Sony",
        "descuento": 0.20,
        "precio": 3500000,
        "stock": 12
    }

]

saldo_cliente = 0
carrito = []


def mostrar_inventario():

    print("\n======= INVENTARIO =======")

    if len(equipos) == 0:

        print("No hay equipos registrados.")
        return

    for posicion, equipo in enumerate(equipos):

        print(f"""
POSICIÓN: {posicion}

Nombre: {equipo["nombre"]}
Marca: {equipo["marca"]}
Precio: ${equipo["precio"]}
Descuento: {equipo["descuento"] * 100}%
Stock: {equipo["stock"]}

----------------------------
""")


def agregar_equipo():

    try:

        nombre = input(
            "Ingrese el nombre del equipo: "
        ).strip()

        marca = input(
            "Ingrese la marca del equipo: "
        ).strip()

        precio = float(
            input("Ingrese el precio: ")
        )

        descuento = float(
            input("Ingrese el descuento (ejemplo 0.10): ")
        )

        stock = int(
            input("Ingrese el stock: ")
        )

        # VALIDACIÓN CON AND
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

            print(
                "\nEl precio y stock deben ser mayores a 0."
            )

    except ValueError:

        print(
            "\nERROR: ingresó datos incorrectos."
        )


def buscar_equipo():

    buscar = input(
        "\nIngrese el nombre o marca del equipo: "
    ).lower()

    encontrado = False

    for equipo in equipos:

        # OR
        if (
            buscar == equipo["nombre"].lower()
            or buscar == equipo["marca"].lower()
        ):

            encontrado = True

            print(f"""
======= EQUIPO ENCONTRADO =======

Nombre: {equipo["nombre"]}
Marca: {equipo["marca"]}
Precio: ${equipo["precio"]}
Descuento: {equipo["descuento"] * 100}%
Stock: {equipo["stock"]}

=================================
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

            precio_final = precio - (
                precio * descuento
            )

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

        print("\nEl equipo no existe.")


def eliminar_equipo():

    nombre = input(
        "\nIngrese el nombre del equipo a eliminar: "
    ).lower()

    for equipo in equipos:

        if equipo["nombre"].lower() == nombre:

            posicion = equipos.index(equipo)

            print(
                f"\nPosición encontrada: {posicion}"
            )

            eliminado = equipos.pop(posicion)

            print(f"""
Equipo eliminado correctamente.

Nombre: {eliminado["nombre"]}
""")

            break

    else:

        print("\nEquipo no encontrado.")


def equipos_premium():

    print("\n======= EQUIPOS PREMIUM =======")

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


def cargar_saldo():

    global saldo_cliente

    try:

        dinero = float(
            input(
                "\n¿Cuánto dinero tiene el cliente?: "
            )
        )

        if dinero > 0:

            saldo_cliente += dinero

            print(f"""
Saldo cargado exitosamente.

Saldo actual: ${saldo_cliente}
""")

        else:

            print(
                "\nEl saldo debe ser mayor a 0."
            )

    except ValueError:

        print(
            "\nDebe ingresar números válidos."
        )


def comprar_producto():

    global saldo_cliente

    nombre = input(
        "\nIngrese el nombre del producto: "
    ).lower()

    for equipo in equipos:

        if equipo["nombre"].lower() == nombre:

            # VALIDAR STOCK
            if equipo["stock"] <= 0:

                print(
                    "\nNo hay stock disponible."
                )

                return

            precio = equipo["precio"]

            descuento = equipo["descuento"]

            precio_final = precio - (
                precio * descuento
            )

            print(f"""
======= FACTURA =======

Producto: {equipo["nombre"]}

Precio original: ${precio}

Descuento: {descuento * 100}%

Total a pagar: ${precio_final}

Saldo disponible: ${saldo_cliente}

=======================
""")

            # VALIDAR SALDO
            if saldo_cliente >= precio_final:

                confirmar = input(
                    "\n¿Desea comprar el producto? (si/no): "
                ).lower()

                if confirmar == "si":

                    # DESCONTAR SALDO
                    saldo_cliente -= precio_final

                    # BAJAR STOCK
                    equipo["stock"] -= 1

                    # AGREGAR AL CARRITO
                    carrito.append(
                        equipo["nombre"]
                    )

                    print(f"""
Compra realizada exitosamente.

Saldo restante: ${saldo_cliente}

Stock restante: {equipo["stock"]}
""")

                    # SUBIR PRECIO SI STOCK < 25
                    if equipo["stock"] < 25:

                        aumento = (
                            equipo["precio"] * 0.05
                        )

                        equipo["precio"] += aumento

                        print(f"""
El precio aumentó un 5%
por bajo stock.

Nuevo precio:
${equipo["precio"]}
""")

                else:

                    print(
                        "\nCompra cancelada."
                    )

            else:

                print(
                    "\nSaldo insuficiente."
                )

            return

    print("\nProducto no encontrado.")


def mostrar_carrito():

    print("\n======= COMPRAS =======")

    if len(carrito) == 0:

        print(
            "No hay productos comprados."
        )

    else:

        for producto in carrito:

            print(f"- {producto}")

    print(f"""
Saldo actual:
${saldo_cliente}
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
7. Cargar saldo
8. Comprar producto
9. Ver compras
10. Salir

===========================
""")

            opcion = int(
                input("Ingrese una opción: ")
            )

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
                    equipos_premium()

                case 7:
                    cargar_saldo()

                case 8:
                    comprar_producto()

                case 9:
                    mostrar_carrito()

                case 10:

                    print(
                        "\nSaliendo del sistema..."
                    )

                    break

                case _:

                    print(
                        "\nOpción inválida."
                    )

        except ValueError:

            print(
                "\nDebe ingresar un número válido."
            )


if __name__ == "__main__":
    interfaz()
