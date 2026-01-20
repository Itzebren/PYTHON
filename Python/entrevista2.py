#El Problema: Dada una lista de palabras, agrupa aquellas que sean anagramas entre sí
# (que tengan las mismas letras pero en diferente orden). Debes usar Diccionarios y Bucles.
#Input: ["amor", "roma", "perro", "mora", "ropa"]
#Output esperado (el orden de los grupos no importa): [['amor', 'roma', 'mora'], 
# ['perro'], ['ropa']]
#Restricción: No puedes usar import collections.
#Piensa en qué tienen en común "amor" y "roma". Si ordenas sus letras alfabéticamente,
# ambas se convierten en "amor".
#Usa esa versión ordenada como clave (key) de tu diccionario.



palabras = ["amor", "roma", "perro", "mora", "ropa"]
grupos = {}

for palabra in palabras:
    # 1. Ordenamos las letras para crear una "firma" única
    # sorted("roma") devuelve ['a', 'm', 'o', 'r'], join lo une: "amor"
    firma = "".join(sorted(palabra))
    
    # 2. Si la firma no existe en el diccionario, creamos una lista vacía
    if firma not in grupos:
        grupos[firma] = []
    
    # 3. Agregamos la palabra original a su grupo correspondiente
    grupos[firma].append(palabra)

# Convertimos los valores del diccionario a una lista de listas
resultado = list(grupos.values())
print(resultado)
