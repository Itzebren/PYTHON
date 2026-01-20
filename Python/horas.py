#Reto 1: El Cálculo de Horas Extra (Lógica de Negocio)
#Una empresa paga a sus empleados una tarifa por hora normal. Pero si el empleado trabaja más de 40 horas, las horas extra se pagan al doble.
#Pide: Horas trabajadas y tarifa por hora.
#Lógica:
#Si trabaja 40 o menos, el pago es horas * tarifa.
#Si trabaja más de 40: Paga las primeras 40 a tarifa normal + las horas extra a tarifa doble (tarifa * 2).
#Ejemplo:
#Entrada: 45 horas, pago de 10.
#Cálculo: (40 * 10) + (5 * 20) = 500.

horas = (int(input("Ingresa tus horas trabajadas: ")))
tarifa =(int(input("Ingresa la tarifa de pago: ")))
if horas <= 40:
    pago=horas*tarifa
else: 
    horas_extra=horas-40
    pago=(horas_extra*2*tarifa)+(40*tarifa)

print(pago)