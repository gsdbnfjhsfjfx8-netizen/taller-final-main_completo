#tercer ejemplo de varios condicionaes 
nota = float(input("nota (0-10):"))

if nota >= 9.0:
        print ("excelente")
elif nota >= 7.0:
        print ("bien")
elif nota >= 6.0:
        print ("suficiente")
elif nota >= 0.0:
        print ("reprobo")
else:
        print ("nota invalida")

#cuarto ejemplo de usuario y contraseña 
usuario = input("usuario:")
password = input("contraseña:")
if usuario == "admin":
    if password == "1234": 
        print ("acceso cocedidio")
        print ("bienvenido, admin")
    else:
           print("contraseña incorrecta")
else:
       print("usuario no encontardo")