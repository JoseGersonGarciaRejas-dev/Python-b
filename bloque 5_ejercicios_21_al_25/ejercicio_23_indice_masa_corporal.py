# Ejercicio 23: Índice de Masa Corporal
# Calcula el IMC y categoriza en Bajo, Normal o Sobrepeso.

peso = float(input("Peso en kilogramos: "))
estatura = float(input("Estatura en metros: "))

if estatura <= 0:
    print("La estatura debe ser mayor que cero")
else:
    imc = peso / (estatura ** 2)
    print("Tu IMC es:", round(imc, 2))

    if imc < 18.5:
        print("Categoría: Bajo peso")
    elif imc < 25:
        print("Categoría: Normal")
    else:
        print("Categoría: Sobrepeso")
