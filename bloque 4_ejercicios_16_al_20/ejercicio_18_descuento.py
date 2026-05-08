# Ejercicio 18: Descuento
# Si la compra es mayor a $100, aplica 10% de descuento.

compra = float(input("Valor de la compra: $"))

if compra > 100:
    descuento = compra * 0.10
    total = compra - descuento
    print("Descuento aplicado: $", round(descuento, 2))
    print("Total a pagar: $", round(total, 2))
else:
    print("No aplica descuento")
    print("Total a pagar: $", round(compra, 2))
