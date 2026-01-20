#Ejercicio 1: El Portero Digital
#Simula un sistema de login simple. Tienes una contraseña guardada en una variable (por ejemplo: secreto = "Python123").
#Pide: Una contraseña al usuario.
#Condición:
#Si coincide exactamente con la guardada: Imprime "Acceso concedido".
#Si no coincide: Imprime "Acceso denegado".

secreto="HolaMundo"
contraseña=input("Ingresa tu contraseña")

if contraseña==secreto:
    print("Contraseña correcta")
else: 
    print("contraseña incorrecta")