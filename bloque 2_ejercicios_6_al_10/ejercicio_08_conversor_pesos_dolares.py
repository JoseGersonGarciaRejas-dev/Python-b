# Ejercicio 8: Conversor
# Convierte Bolivianos (BOB) a Dólares (USD) usando un tipo de cambio fijo.

try:
    # Cambiamos el nombre de la variable para que sea coherente con el comentario
    bolivianos = float(input("Cantidad en bolivianos: "))
    
    tipo_cambio = 6.96 # 1 dólar = 6.96 BOB
    
    # Cálculo
    dolares = bolivianos / tipo_cambio
    
    # Salida formateada
    print(f"Equivalente en dólares: ${dolares:.2f}")

except ValueError:
    print("Por favor, introduce un número válido.")
