contador_impar = 0

for i in range(1,30):

 if i % 2 == 0:

  continue

 print(i,end= " ")

 contador_impar += 1

print()
print ("la cantidad de los impares: ",contador_impar)

suma_impar = 0 

for i in range(1,30):
    if i % 2 == 0:
        continue

    suma_impar += i
print ("la suma de los numeros impares es igual a: ",suma_impar)
