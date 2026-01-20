#Crea un programa que pregunte al usuario en qué año nació y calcule cuántos años tendrá al finalizar el 2026.
#Entrada: Un año (ej. 1995).
#Proceso: Restar ese año al año actual (2026).
#Salida: "Este año cumplirás X años".
#Pista: Recuerda convertir la entrada a número.

edad = (int(input("ingresa tu año de nacimiento:")))
edad= 2026-edad
print("Tienes ", edad, " años")
