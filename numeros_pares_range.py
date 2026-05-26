# Creamos una variable llamada contador_pares y la iniciamos en cero para contar los pares
contador_pares = 0
# Bucle for que recorre los números del 1 al 20; range(1,21) genera valores del 1 al 20
for i in range(1, 21):	 
    # Verificamos si el número es impar usando %; si el resto al dividir entre 2 no es 0, es impar
  if i % 2 != 0:  
    # continue salta el resto del bucle para este número y pasa al siguiente i
    continue	 
   # Imprime el número par en la misma línea gracias a end=' ' que evita el salto de línea
  print(i, end=' ')	 
    # Si llegamos aquí, significa que i es par, así que sumamos 1 al contador_pares para contar este número par
  contador_pares = contador_pares + 1	 

print() 
# Muestra cuántos números pares encontramos; debe ser 10 (2,4,6...20)
print('Total de números pares:', contador_pares)	
# Creamos otra variable para acumular la suma de todos los números pares
suma_pares = 0	
# Segundo bucle for para recorrer de nuevo del 1 al 20 y calcular la suma
for i in range(1, 21):	
# Misma condición: si es impar lo saltamos con continue para solo sumar pares
  if i % 2 != 0:	
# Salta este número impar y regresa al inicio del bucle con el siguiente i
    continue	
# Acumulamos el valor de i en suma_pares solo cuando i es par
  suma_pares = suma_pares + i	
# Muestra la suma total de todos los pares del 1 al 20; el resultado es 110
print('Suma de números pares:', suma_pares)	
# se crea otra variable para guardar el mayor número par que encontremos; iniciamos en 0
mayor = 0
# Tercer bucle for para encontrar el mayor número par del rango
for i in range(1, 21):	
# Si el número es impar lo ignoramos con continue
  if i % 2 != 0:	
# Salta el impar y continúa con el siguiente número del bucle
    continue	
   # Comparamos si i es mayor que el valor que tenemos guardado en mayor
  if i > mayor:	 
     # Si i es mayor, actualizamos mayor con ese nuevo valor; al final tendrá el mayor par
    mayor = i	
    # Muestra el mayor número par encontrado; en el rango 1-20 ese número es 20 
print('El mayor número par es:', mayor)	 