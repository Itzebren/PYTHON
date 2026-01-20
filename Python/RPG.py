#El Escenario: Estás programando la lógica de daño para un videojuego. Un enemigo ataca al jugador. 
# El daño final depende de los tipos de elementos (Fuego, Agua, Planta) y el equipamiento.

# Estadísticas del Jugador
jugador = {
    "vida": 100,
    "defensa": 15,
    "equipo": {"casco", "escudo", "botas"}, # Set (Conjunto)
    "resistencia": "Fuego" # String
}

# Ataque recibido
ataque = {
    "daño_base": 40,
    "tipo": "Fuego",
    "es_critico": True # Booleano
}

#Calcula el daño potencial:
#Si es_critico es True, el daño_base se multiplica por 1.5 (Aritmética).
#Verifica la mitigación de daño:
# Si el jugador tiene "escudo" en su set de equipo, reduce el daño en 10 puntos.
# Si la resistencia del jugador es igual al tipo de ataque, el daño se reduce a la mitad (división / 2).
# Nota: Aplica primero la reducción por escudo, luego la resistencia.
# Calcula el daño final: (Daño Potencial - Defensa del jugador). Ojo: El daño no puede ser negativo.
# Determina el estado:
# Si la vida resultante es > 0: Imprime "Sobreviviste con X vida".
# Si la vida es <= 0: Imprime "Game Over".

daño_potencial=ataque["daño_base"]

if ataque["es_critico"]==True:
    daño_potencial=daño_potencial*1.5
    
if "escudo" in jugador["equipo"]:
    daño_potencial=daño_potencial-10
if jugador["resistencia"]==ataque["tipo"]:
    daño_potencial=daño_potencial/2

daño_final=daño_potencial-jugador["defensa"]

if daño_final < 0:
    daño_final = 0

vida_final=jugador["vida"]-daño_final

if vida_final>0:
    print("Sobreviviste con: ", vida_final,  "vida")
else:
    print("Game over")
    
    