def invertir_cadena_manual(texto):
    cadena_invertida = ""
    
    # Calculamos la longitud de la cadena
    longitud = len(texto)
    
    # Usamos un bucle for con range para ir hacia atrás.
    # range(inicio, fin, paso)
    # inicio: longitud - 1 (el último índice válido)
    # fin: -1 (para que llegue hasta el índice 0)
    # paso: -1 (para ir descontando)
    for i in range(longitud - 1, -1, -1):
        cadena_invertida += texto[i]
        
    return cadena_invertida

# --- Prueba del programa ---
entrada = "Hola mundo"
resultado = invertir_cadena_manual(entrada)

print(f"Entrada: {entrada}")
print(f"Salida:  {resultado}")