# Ejercicio 17: Login Básico
# Permite acceso solo si el usuario es admin y la clave es 1234.

usuario = input("Usuario: ")
clave = input("Clave: ")

if usuario == "admin" and clave == "1234":
    print("Acceso permitido")
else:
    print("Acceso denegado")
