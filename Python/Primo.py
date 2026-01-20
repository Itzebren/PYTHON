#Escribe un programa que se encargue de comprobar si un número es o no primo.
#Hecho esto, imprime los números primos entre 1 y 100.
 
for numero in range(1,101):
    primo = True
    if numero <= 1:
        primo = False
    
    
    for i in range(2, numero):
        if numero % i == 0:
            primo = False
            break
            
    if primo == True:
        print(numero)
        print("Es primo")
        
