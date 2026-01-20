while True:
    entrada = input("Introduce un número o escribe 'salir': ")

    if entrada == 'salir':
        print("Programa terminado")
        break
        n = int(entrada)

        if n % 2 == 0:
            print("Es un número par")
        else:
            print("Es un número impar")

   