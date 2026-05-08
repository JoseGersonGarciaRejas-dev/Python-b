# Ejercicio 7: Calculadora de Edad
# Pide el año de nacimiento y calcula la edad actual.

from datetime import datetime

anio_nacimiento = int(input("Escribe tu año de nacimiento: "))
anio_actual = datetime.now().year
edad = anio_actual - anio_nacimiento

print("Tu edad aproximada es:", edad, "años")
