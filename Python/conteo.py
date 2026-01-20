#Tienes esta lista de predicciones: predicciones = [1, 0, 1, 1, 0, 2, 0, 1]
#Crea un diccionario vacío llamado conteo.
#Recorre la lista y cuenta cuántas veces aparece cada número. El resultado debería verse así: {1: 4, 0: 3, 2: 1}.
#Pista: Usa un bucle for y condicionales if/else (o el método .get()).

predicciones = [1, 0, 1, 1, 0, 2, 0, 1]
conteo = {}

for p in predicciones:
    if p in conteo:
        conteo[p] += 1
    else:
        conteo[p] = 1

print(conteo) 
