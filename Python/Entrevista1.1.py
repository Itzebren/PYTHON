# Analiza este código SIN ejecutarlo primero
fila = [0, 0]
tablero = [fila, fila, fila] # Creas un tablero de 3x2

tablero[0][0] = 99 # Intentas cambiar solo la esquina superior izquierda

print(tablero)


#Pregunta de entrevista:

#¿Cuál es la salida exacta?

#¿Por qué sucede esto y cómo lo arreglarías usando
# lo que sabes de bucles o constructores de listas?
#Salida: [[99, 0], [99, 0], [99, 0]]

tablero_correcto = []
for _ in range(3):
    tablero_correcto.append([0, 0]) 
    print(tablero_correcto)

# Ahora tablero_correcto[0][0] = 99 solo afecta la primera lista.