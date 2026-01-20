# --- LISTA ---
lista = [1, 2, 2, 3]
lista[0] = 99        # ¡PERMITIDO! Cambiamos el primer valor
print(lista)         # Salida: [99, 2, 2, 3] (Ordenada y con duplicados)

# --- TUPLA ---
tupla = (1, 2, 2, 3)
# tupla[0] = 99      # ¡ERROR! No se puede modificar una tupla
print(tupla)         # Salida: (1, 2, 2, 3)

# --- CONJUNTO ---
conjunto = {1, 2, 2, 3}
print(conjunto)      # Salida: {1, 2, 3} (Eliminó el 2 duplicado automáticamente)
# print(conjunto[0]) # ¡ERROR! No tienen orden ni índices


# DICCIONARIO 
diccionario = {'altura':1.85, 'nombre':"brenda"}
print(diccionario['altura']+5)