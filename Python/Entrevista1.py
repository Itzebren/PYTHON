def es_anagrama_diccionario(palabra1, palabra2):
    # 1. Normalizar: minúsculas y quitar espacios (importante para frases)
    p1 = palabra1.lower().replace(" ", "")
    p2 = palabra2.lower().replace(" ", "")
    
    # Si tienen longitudes diferentes, imposible que sean anagramas
    if len(p1) != len(p2):
        return False

    # 2. Crear diccionarios vacíos (nuestras "cubetas" de letras)
    conteo1 = {}
    conteo2 = {}

    # 3. Contar letras de la primera palabra
    for letra in p1:
        if letra in conteo1:
            conteo1[letra] += 1   # Si ya existe, sumamos 1
        else:
            conteo1[letra] = 1    # Si es nueva, la inicializamos en 1

    # 4. Contar letras de la segunda palabra
    for letra in p2:
        # Usamos .get() como vimos en el quiz para simplificar
        conteo2[letra] = conteo2.get(letra, 0) + 1

    # 5. Comparar si los diccionarios son idénticos
    return conteo1 == conteo2

# --- Prueba ---
p_uno = "Amor"
p_dos = "Roma"
print(f"¿Son anagramas '{p_uno}' y '{p_dos}'?: {es_anagrama_diccionario(p_uno, p_dos)}")