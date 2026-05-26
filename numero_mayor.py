num1 = int(input("ingrese el primer numero: "))
num2 = int(input("ingrese el segundo numero: "))
num3 = int(input("ingrese el tercer numero: "))
num4 = int(input("ingrese el cuarto numero: "))
if num1 > num2 and num1 > num3 and num1 > num4:
    print ("el numero mayor es:", num1)
elif num2 > num1 and num2 > num3 and num2 > num4:
    print ("el numero mayor es:", num2) 
elif num3 > num1 and num3 > num2 and num3 > num4:
    print ("el numero mayor es:", num3)
elif num4 > num1 and num4 > num2 and num4 > num3:
    print ("el numero mayor es:", num4)
else:
    print ("los numeros son iguales")

