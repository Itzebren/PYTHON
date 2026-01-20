#Ejercicio 1: El Limpiador de Datos Financieros (ETL Básico)
#Situación: Recibes un string "sucio" proveniente de un servidor antiguo. 
# Contiene el nombre de un producto, su precio y la moneda, pero todo está desordenado y con caracteres basura.

texto_sucio = "  #$$ Producto:Laptop Gamer__  ;;  Precio:950.50  ;;  Moneda:USD  "
#Tu Misión:
# Limpiar el nombre del producto (quitar espacios, _, Product: y #$$).
# Extraer el precio y convertirlo a float.
# Extraer la moneda.
# Lógica: Si la moneda es "USD" y el precio es menor a 1000.00, imprime: "¡Oferta! [Nombre] por solo [Precio] dólares".
# Si no, imprime: "Precio normal para [Nombre]".
# Restricción: Usa split, replace, strip (si lo conoces, si no usa replace), y slicing [:].



listalimpia=texto_sucio.split(";")
print(listalimpia)

lista1=listalimpia[0].replace("#$$","").replace("Producto:","").replace("__","").strip()
print(lista1)



lista2=listalimpia[2].replace("Precio:","").strip()
lista2=float(lista2)
print(lista2)


lista3=listalimpia[4].replace("Moneda:","").strip()
print(lista3)


if lista3=="USD" and lista2<1000.00:
    print("Oferta!",lista1," por solo",lista2," dolares")
else:
    print("precio normal para ",lista1)