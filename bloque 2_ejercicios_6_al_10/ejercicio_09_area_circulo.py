# Ejercicio 9: Área de Círculo
# Solicita el radio y calcula el área usando pi * r^2.

import math

radio = float(input("Escribe el radio del círculo: "))
area = math.pi * radio ** 2

print("El área del círculo es:", round(area, 2))
