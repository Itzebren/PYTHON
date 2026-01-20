#Escribe un programa que imprima los 50 primeros números de la sucesión
#de Fibonacci empezando en 0.
 #La serie Fibonacci se compone por una sucesión de números en
 #la que el siguiente siempre es la suma de los dos anteriores.
 #0, 1, 1, 2, 3, 5, 8, 13...
 
# Inicializamos los dos primeros números de la serie
def fibonacci():
    prev = 0
    curr = 1
    
    for i in range(50):
        print(f"{i + 1}: {prev}")
        
        # Calculamos el siguiente número y actualizamos las variables
        next_num = prev + curr
        prev = curr
        curr = next_num

fibonacci()