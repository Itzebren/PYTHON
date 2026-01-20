#Reto 2: El Comparador de Precios (Comparación)
# Crea un programa que pida el precio de dos productos diferentes.
#Entrada: Precio 1 y Precio 2.
#Lógica: Si el precio1 es menor (<) que el precio2, imprime "Compra el primero". Si no, imprime "Compra el segundo".

p1= float(input("Ingresa el precio de tu primer producto: "))
p2= float(input("Ingresa el precio de tu segundo producto: "))

if p1 < p2:
    print("compra el primero")
else:
    print("compra el segundo")