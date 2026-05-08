# Ejercicio 16: Año Bisiesto
# Determina si un año es bisiesto.
# Regla completa: divisible entre 4 y no entre 100, excepto si es divisible entre 400.

anio = int(input("Escribe un año: "))

if (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0):
    print("El año es bisiesto")
else:
    print("El año no es bisiesto")
