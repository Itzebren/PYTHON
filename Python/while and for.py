
#creando un contador que va a ir sumandose
contador = 0

# mientras que la condicion se cumpla, el bucle se va seguir ejecutando
# (vuelta, tras vuelta se verifica la condicion)
while contador < 16:
    contador+= 1
    print(contador)
    
    
    
    
    diccionario = {
    "nombre": "Lucas",
    "apellido":"Dalto",
    "subs": 1000000
}

#recorriendo diccionario para obtener las claves
for key in diccionario:
    key
    print(f"la clave es: {key}")
    
    
#recorriendo diccionario con items() para obtener las claves y los valores
for datos in diccionario.items():
    key = datos[0]
    value = datos[1]
    print(f"la clave es: {key} y el valor es: {value}")