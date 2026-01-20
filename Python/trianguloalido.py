#Reto 2: El Validador de Triángulos (Comparación Estricta)
#No cualquier combinación de tres líneas forma un triángulo. Para que un triángulo sea válido, la suma de dos de sus lados siempre debe ser mayor al tercer lado.
#Pide: Medida del Lado A, Lado B y Lado C (floats).
#Lógica: Tienes que verificar tres condiciones al mismo tiempo:
#A + B > C
#A + C > B
#B + C > A
#Salida: "Es un triángulo válido" o "No se puede formar un triángulo".

A=float(input("Ingresa tu primer lado"))
B=float(input("Ingresa tu segundo lado"))
C=float(input("Ingresa tu tercer lado"))
if A+B>C or A+C>B or C+B>A:
    print("Es un triangulo valido")
else:
    print("No es valido")