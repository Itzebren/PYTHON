#Ejercicio 2: El Validador de Contraseñas "Paranoico"
#Situación: Estás creando el backend de un banco. 
# Necesitas validar si una contraseña es segura basándote en reglas muy estrictas usando Operadores Lógicos y Métodos de Cadena.
#Datos de entrada (prueba con varios valores):
#password = "SuperClave123."
#usuario = "JuanPerez"

#Tu Misión: Crea una estructura de if/elif/else que valide TODAS estas condiciones:
#La contraseña NO puede ser puramente alfanumérica (debe tener al menos un símbolo, 
# usa isalpha() y isnumeric() para deducir esto o isalnum()).
#La contraseña debe tener más de 10 caracteres.
#La contraseña NO puede contener el nombre de usuario (sin importar mayúsculas o minúsculas).
#La contraseña NO puede empezar con un número.
#Salida esperada: Imprime True si pasa todo, o el error específico si falla (ej: "Error: La contraseña contiene el usuario").

usuario=input("ingresa tu usuario: ")
contrasena=input("ingresa tu contraseña:")
longitud=len(contrasena)


if contrasena.isalnum():
    validacion=True
    if longitud>10:
        validacion=True
        if contrasena in usuario:
            validacion=True
            if not contrasena[0].isnumeric():
                validacion=True
                print(validacion)
            else:
                print("Tu contraseña inicia con un numero")
        else: 
            print("Tu contraseña es tu usuario")
            
    else:
        print("Tu contraseña debe tener minimo 11 caracteres")
    
else: 
    print("No tienes numeros en tu contraseña")
    
