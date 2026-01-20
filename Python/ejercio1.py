# Tienes esta lista: etiquetas = ["manzana", "pera", "manzana", "uva", "pera", "banana"]
#Crea una variable llamada etiquetas_unicas que contenga solo las frutas únicas.
#Convierte ese resultado de nuevo a una lista ordenada alfabéticamente.
#Imprime cuántas categorías únicas tienes.

etiquetas = ["manzana", "pera", "manzana", "uva", "pera", "banana"]
etiquetas_unicas = set(etiquetas)
print(etiquetas_unicas)
lista = list(etiquetas_unicas)
lista = sorted(lista)
print(lista)
print(len(lista))
