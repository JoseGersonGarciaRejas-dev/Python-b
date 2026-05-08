# Ejercicio 22: Clasificador de Notas
# Convierte una nota de 0 a 100 en A, B, C, D o F.

nota = float(input("Escribe una nota entre 0 y 100: "))

if nota < 0 or nota > 100:
    print("Nota fuera de rango")
elif nota >= 90:
    print("Calificación: A")
elif nota >= 80:
    print("Calificación: B")
elif nota >= 70:
    print("Calificación: C")
elif nota >= 60:
    print("Calificación: D")
else:
    print("Calificación: F")
