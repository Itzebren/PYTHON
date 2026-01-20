#Aprobado o Reprobado (Lógica y Promedio)
#Pide al usuario 3 calificaciones (del 0 al 10).
#Proceso:
#Calcula el promedio: (nota1 + nota2 + nota3) / 3.
#Usa if: Si el promedio es mayor o igual a 6 Y (and) menor o igual a 10, imprime "Aprobaste".
#Usa else: Si no, imprime "Reprobaste o hay un error en las notas".

cal1 = (float(input("Ingresa tu primer calificacion: ")))
cal2 = (float(input("Ingresa tu segunda calificacion: ")))
cal3 = (float(input("Ingresa tu tercer calificacion: ")))

if cal1<1 or cal2<1 or cal3 < 1:
    print("calificación no valida")
elif cal1>11 or cal2>11 or cal3 > 11:
    print("calificación no valida")
    
else:
    promedio= (cal1+cal2+cal3)/3
    if promedio >= 6:
        print("Aprobaste")
    else:
        print("Reprobaste")