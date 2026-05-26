#cuarto ejemplo de usuario y contraseña 
usuario = input("usuario:")
password = input("contraseña:")
if usuario == "daniel":
    if password == "Dani.1031813225": 
        print ("acceso concedido")
        print ("bienvenido, admin")
    else:
           print("contraseña incorrecta")
else:
       print("usuario no encontardo")