# Ejercicio 21: Calculadora Simple
# Suma, resta, multiplica o divide según elija el usuario.

numero_1 = float(input("Primer número: "))
numero_2 = float(input("Segundo número: "))

print("Operaciones disponibles: suma, resta, multiplicacion, division")
operacion = input("Escribe la operación: ").lower()

if operacion == "suma":
    resultado = numero_1 + numero_2
    print("Resultado:", resultado)
elif operacion == "resta":
    resultado = numero_1 - numero_2
    print("Resultado:", resultado)
elif operacion == "multiplicacion":
    resultado = numero_1 * numero_2
    print("Resultado:", resultado)
elif operacion == "division":
    if numero_2 != 0:
        resultado = numero_1 / numero_2
        print("Resultado:", resultado)
    else:
        print("Error: no se puede dividir entre cero")
else:
    print("Operación no válida")
