#Calcula el precio de la entrada basándote en la edad del cliente.
#Pide: La edad (entero).
#Reglas:
#Si tiene menos de 4 años: Entra gratis.
#Si tiene entre 4 y 18 años (inclusive): Paga $5.
#Si es mayor de 18 años: Paga $10.


edad=int(input("Ingresa tu eadad"))
if edad < 4:
    print("Entras gratis")
elif edad>=4 & edad<=18:
    print("Pagas 5")
else: 
    print("Pagas 10 ")