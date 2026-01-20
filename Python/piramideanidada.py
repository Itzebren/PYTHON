def piramide_anidada(n):
    """Imprime una pirámide de asteriscos de altura 'n' usando bucles anidados."""
    for i in range(n): # Bucle para las filas
        # Imprimir espacios para centrar
        for x in range(n - i - 1):
            print(' ', end='')
        # Imprimir asteriscos (2*i + 1 para la forma de pirámide)
        for x in range(2 * i + 1):
            print('*', end='')
        print() # Salto de línea al final de cada fila

# Pedir al usuario la altura
altura = int(input("Introduce la altura de la pirámide: "))
piramide_anidada(altura)
