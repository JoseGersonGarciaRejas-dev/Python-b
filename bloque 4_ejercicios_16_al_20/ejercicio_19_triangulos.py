# Ejercicio 19: Triángulos
# Pide 3 lados y decide si puede formarse un triángulo.

lado_1 = float(input("Lado 1: "))
lado_2 = float(input("Lado 2: "))
lado_3 = float(input("Lado 3: "))

if lado_1 + lado_2 > lado_3 and lado_1 + lado_3 > lado_2 and lado_2 + lado_3 > lado_1:
    print("Sí se puede formar un triángulo")
else:
    print("No se puede formar un triángulo")
