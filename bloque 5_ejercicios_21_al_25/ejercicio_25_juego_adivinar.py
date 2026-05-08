# Ejercicio 25: Juego de Adivinar
# Define un número secreto y deja que el usuario intente una vez.

numero_secreto = 7
intento = int(input("Adivina el número secreto del 1 al 10: "))

if intento == numero_secreto:
    print("Correcto. Adivinaste el número secreto")
elif intento < numero_secreto:
    print("Incorrecto. El número secreto es mayor")
else:
    print("Incorrecto. El número secreto es menor")
