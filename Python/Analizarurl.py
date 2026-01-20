# --- Ejercicio 3: Analizador de URL y Seguridad ---
# 1. Verificar si la URL es segura
# Usa startswith() para ver si empieza con "https://"
# 2. Extraer el dominio
# Pista: Si haces split con "/", fíjate en qué posición queda "www.google.com"
# 3. Verificar si es el dominio prohibido (True/False)
# Compara la variable donde guardaste el dominio con "dominio_prohibido"
# 4. Contar parámetros de búsqueda
# Cuenta cuántas veces aparecen los separadores (como "+" o "&") usando count()
# 5. Lógica Final (Reto Extra)
# Si es https Y el dominio NO es el prohibido:
#    Imprime: "Navegación Segura en [Dominio]"
# De lo contrario (else):
#    Imprime: "¡ALERTA DE SEGURIDAD!"

# Datos de entrada
url = "https://www.google.com/search?q=python+curso"
dominio_prohibido = "hackers.com"

dominio=url.split("/")
dominio=dominio[2]

if url.startswith("https"):
    dominio2=True   
    if dominio!= dominio_prohibido:
        dominio2=True
        if dominio2==True:
            print("Navegacion segura en dominio:", dominio)
else:
    print("ALERTA DE SEGURIDAD")
    
    
   
contar=url.count("+")
print("Hay +", contar, "veces")
contar=url.count("&")
print("Hay &", contar, "veces")


