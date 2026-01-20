#El Escenario: Un dron de entrega debe verificar si un punto de entrega
# está dentro de su zona de cobertura y si tiene batería suficiente para volver.
import math
# Tupla (x, y)
base = (0, 0)
destino = (12, 5) 

# Datos del Dron
bateria_actual = 25 # Porcentaje
consumo_por_km = 0.8 # % de batería por km
rango_maximo_km = 20
zona_prohibida_x = (15, 20) # Rango prohibido en eje X


distanciae=math.sqrt(math.pow((base[0]-destino[0]),2)+(math.pow((base[1]-destino[1]),2)))

bateria_necesario=distanciae*2*consumo_por_km

coordenadaver = zona_prohibida_x[0] <= destino[0] <= zona_prohibida_x[1]

if distanciae<=rango_maximo_km and bateria_actual>=bateria_necesario and not coordenadaver:
    print("Dron evaluado")