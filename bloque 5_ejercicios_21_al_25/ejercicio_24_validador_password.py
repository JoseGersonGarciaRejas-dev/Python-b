# Ejercicio 24: Validador de Password
# Verifica que una clave tenga más de 8 caracteres.

clave = input("Escribe una clave: ")

if len(clave) > 8:
    print("Clave válida")
else:
    print("Clave inválida: debe tener más de 8 caracteres")
