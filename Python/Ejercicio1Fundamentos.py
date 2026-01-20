#EJERCICIO 1: El Validador de Cadenas "One-Liner" 
# REGLAS A VALIDAR:
# 1. Eliminar espacios al inicio y final.
# 2. Verificar si TODOS los caracteres son alfanuméricos tras limpiar.
# 3. La longitud debe ser exactamente de 14 caracteres.
# 4. Debe terminar con "t0".
# 5. EXCEPCIÓN: Si la contraseña es exactamente "ADMIN_ROOT", también es válida.
# OBJETIVO: Imprimir True o False según corresponda.



#EL MIO
entrada1 = "  C0dig0_S3cret0  "
entrada1=entrada1.replace("  ","")
longitud=len(entrada1)
 
if entrada1.isalnum() and longitud==14 and entrada1.endswith("t0"):
    result=True
else:
    result=False
    
    
print(result)
#OPTIMIZADO
entrada = "  C0dig0_S3cret0  "
clean = entrada.strip()

# Guardamos directamente True o False en la variable
es_valida = (clean.isalnum() and len(clean) == 14 and clean.endswith("t0")) or clean == "ADMIN_ROOT"

print(es_valida)