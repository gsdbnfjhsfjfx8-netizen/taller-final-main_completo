intentos = 3
acceso = False

while intentos > 0 and acceso == False:
    nombre_usuario = input("Ingrese nombre de usuario: ")
    clave = input("Ingrese contraseña: ")

    if clave == "python123" and nombre_usuario == "admin":
        acceso = True
        print("Acceso concedido")
    else:
        intentos -= 1

        if intentos > 0:
            print("Clave incorrecta o nombre de usuario incorrecto. Te quedan", intentos, "intentos.")

if acceso == False:
    print("Acceso denegado")