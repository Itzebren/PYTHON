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

texto_limpio=texto_sucio.replace(";","")
texto_limpio=texto_limpio.replace("#$$","")
texto_limpio=texto_limpio.replace("Producto:","")
texto_limpio=texto_limpio.replace("#$$","")
texto_limpio=texto_limpio.replace("__","")
print(texto_limpio)

#texto_limpio=texto_limpio.split()
#print(texto_limpio)

lista=texto_limpio.split()

Precio=texto_limpio.replace("Precio:","")
Precio=Precio.split()
Precio=float(Precio[2])
print(Precio)


Moneda=texto_limpio.replace("Moneda:","")
Moneda=Moneda.split()
Moneda=(Moneda[3])
print(Moneda)

if Moneda=="USD" and Precio<1000.00:
    print("¡Oferta!", lista[0], "por solo", Precio, "dolares")
else:
    print("Precio normal para: ", lista[0])



