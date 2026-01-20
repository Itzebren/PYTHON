carrito = [
    {"nombre": "Leche", "precio": 20},
    {"nombre": "Huevo", "precio": 45},
    {"nombre": "Chicle", "precio": 5}
]

# 1. Recuperamos la "caja vacía" para acumular
total = 0

# 2. Empezamos el bucle
for i in carrito:
    # 3. Accedemos al precio DE "i" (el producto actual), NO de "carrito"
    # i es el diccionario completo, i["precio"] es el número.
    total = total + i["precio"]

# 4. Imprimimos el resultado final
print(total)