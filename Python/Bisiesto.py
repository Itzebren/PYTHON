#Reto 3: El "Boss Final" - Año Bisiesto (Lógica Booleana Compleja)
#Este es un clásico de entrevistas de programación. Un año es bisiesto si cumple estas reglas:
#Es divisible entre 4.
#PERO si es divisible entre 100, NO es bisiesto.
#A MENOS que también sea divisible entre 400 (entonces SÍ lo es).
#Pide: Un año (ej. 1900, 2000, 2024).
#Tu misión: Escribir un solo if (o una estructura lógica) que diga si es bisiesto o no.
#Pista: Vas a necesitar usar paréntesis para agrupar tus and y or. (Condicion1 y Condicion2) o Condicion3.

año = int(input("Ingresa el año:"))
if ((año % 4 == 0) and ((año % 100 != 0) or (año % 400 == 0))):
    print("Es bisiesto")
else: 
    print("No es bisiesto")
     
    