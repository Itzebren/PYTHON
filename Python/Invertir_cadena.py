# Crea un programa que invierta el orden de una cadena de texto
#sin usar funciones propias del lenguaje que lo hagan de forma automática.
#Si le pasamos "Hola mundo" nos retornaría "odnum aloH"

def invertir_simple(texto):
    cadena_invertida = ""
    for letra in texto:
       
        cadena_invertida = letra + cadena_invertida
    return cadena_invertida

cadenainv=input("Ingresa una cadena")
print(invertir_simple(cadenainv))