
admin = 1
editor = 2
invitado = 3


def interfaz():
   print("""==== bienvenido a ucompensar ====
      ingresa la opcion a escoger:
      \t1.admin
      \t2.editor
      \t3.inivitado
      \t4.salir
      """)
   opcion = int(input("elige un rol: "))
   
def rol(admin, editor, invitado):
  match opcion:
              case 1:
                return "confirme su usuario de admin"
                usuario = input("ingrese usuario: ")

                if usuario == "daniel":
                      return "comprobando usuario...\nacceso concedido"


                usuario = True

                contraseña = input("ingrese contraseña: ")
                
                    if contraseña == "dani.1031813225":
                       print("comprobando contraseña...\nacceso concedido\nbienvedio administrador daniel")

              case 2:
                  return "ingrese "
                  

             
