datos = [10, 20, 30, 40, 50, 60, 70, 80]

# INSTRUCCIONES:
# 1. Invierte la lista SIN usar reverse(), solo usando slicing [::].
# 2. Reemplaza los elementos que originalmente eran el centro (30, 40, 50, 60)
#    por un único string "CENTRO".
#    NOTA: Al invertir, los índices cambian. Calcula bien dónde cortar.
# 3. El resultado final impreso debe ser: [80, 70, 'CENTRO', 20, 10]


datos = datos[::-1] 

datos[2:6] = ["CENTRO"] 

print(datos)


#AQUI EL QUE YO HICE 
datos = [10, 20, 30, 40, 50, 60, 70, 80]

# INSTRUCCIONES:
# 1. Invierte la lista SIN usar reverse(), solo usando slicing [::].
# 2. Reemplaza los elementos que originalmente eran el centro (30, 40, 50, 60)
#    por un único string "CENTRO".
#    NOTA: Al invertir, los índices cambian. Calcula bien dónde cortar.
# 3. El resultado final impreso debe ser: [80, 70, 'CENTRO', 20, 10]

# Escribe tu código aquí abajo:

datos=datos[::-1]
datos[2:5:]="k"
datos[3]="CENTRO"
datos.remove("k")
print(datos)



lo hice asi