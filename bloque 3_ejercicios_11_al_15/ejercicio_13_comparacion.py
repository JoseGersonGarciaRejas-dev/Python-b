# Ejercicio 13: Comparación
# Pide dos números e indica cuál es mayor o si son iguales.

numero_1 = float(input("Escribe el primer número: "))
numero_2 = float(input("Escribe el segundo número: "))

if numero_1 > numero_2:
    print("El primer número es mayor")
elif numero_2 > numero_1:
    print("El segundo número es mayor")
else:
    print("Los dos números son iguales")
