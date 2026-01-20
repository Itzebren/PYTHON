#Crea una única función (importante que sólo sea una) que sea capaz
 #de calcular y retornar el área de un polígono.
 #La función recibirá por parámetro sólo UN polígono a la vez.
 #Los polígonos soportados serán Triángulo, Cuadrado y Rectángulo.
 #Imprime el cálculo del área de un polígono de cada tipo.

def area(poligono):
    tipo = poligono ["tipo"].lower()
    if tipo == "triangulo":
        return (poligono["base"]*poligono["altura"])/2
    elif tipo == "cuadrado":
        return poligono["lado"]*poligono["lado"]
    elif tipo == "rectangulo":
        return poligono["base"]*poligono["altura"]
    else:
        print("No es poligono")



triangulo={"tipo":"triangulo", "base": 5, "altura":10}
cuadrado={"tipo":"cuadrado", "lado":4}
rectangulo={"tipo":"rectangulo", "base": 4, "altura":5}


print(f"Área del triángulo: {area(triangulo)}")
print(f"Área del cuadrado: {area(cuadrado)}")
print(f"Área del rectángulo: {area(rectangulo)}")