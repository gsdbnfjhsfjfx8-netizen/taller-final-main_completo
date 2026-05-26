#primer ejemplo de una sola condicion
edad = int(input('tu edad:'))
if edad >= 18:
    print('eres mayor de edad')
    print('puedes votar')
elif edad < 18:
    print('eres menor de edad') 
    print ('no puedes votar')
