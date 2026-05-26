GRADOS_F = 32
grados_c = float(input("ingrese el valor de °C a convertir: "))
MILLAS = 1609
distancia_km = float(input("ingrese el valor de km a convertir: "))

def convertidor_temperatura(celsius):
    valor = (grados_c * 9/5) + GRADOS_F
    return valor


def convertidor_distancia(kilometros):
    valor = distancia_km / 1609
    return valor

def main():
    try:
        grados_c = float(input("ingrese el valor de °C a convertir: "))

        grados_f = convertidor_temperatura(grados_c)

        print(f"el valor de {grados_c} en fahrenheit es: {grados_f: .2f}")

        distancia_km = float(input("ingrese el valor de km a convertir: "))

        distancia_mll = convertidor_distancia(kilometros)

        print(f"el valor de {distancia_km} en millas es: {distancia_mll: .2f}")

    except ValueError:
        print("error: ingrese un valor numerico")
        print("Error: ingrese un valor numerico")

if __name__== "__main__":
    main()


MILLAS = 1609
distancia_km = float(input("ingrese el valor de km a convertir: "))

def convertidor_distancia(kilometros):
    valor = distancia_km / 1609
    return valor

def main():
    try:
        distancia_km = float(input("ingrese el valor de km a convertir: "))

        distancia_mll = convertidor_distancia(kilometros)

        print(f"el valor de {distancia_km} en millas es: {distancia_mll: .2f}")

    except ValueError:
        print("Error: ingrese un valor numerico")

if __name == "__main__":
    main()
        

        
