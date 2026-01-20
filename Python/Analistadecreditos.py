#El Escenario: Trabajas para una fintech. Debes determinar si un cliente es apto para un crédito
# "Premium", "Estándar" o si debe ser "Rechazado".

#Tu Misión: Escribe un script que realice lo siguiente:

#Calcula el total de deudas sumando manualmente los elementos de la lista (recuerda: aún no usamos bucles, usa índices [0] + [1]...).

#Calcula el ratio de endeudamiento (Total Deudas / Ingresos).

#Aplica la siguiente lógica compleja usando Condicionales, Operadores Lógicos y de Comparación:

#APROBADO PREMIUM: Si tiene buen historial Y (sus ingresos son mayores a 30,000 O tiene más de 1 propiedad) Y su deuda es menor al 30% del ingreso.

#APROBADO ESTÁNDAR: Si tiene buen historial Y gana más del salario mínimo Y su deuda no supera el limite_deuda_ingreso.

#RECHAZADO: Cualquier otro caso.

#Imprime un reporte formateado.

# Datos del cliente (Diccionario con datos simples y compuestos)
cliente = {
    "nombre": "Lucía",
    "edad": 28,
    "ingresos_mensuales": 35000.50,
    "historial_crediticio": True, # True = Bueno, False = Malo
    "deudas_actuales": [4500, 1200, 8000], # Lista de deudas
    "propiedades": ("Auto", "Departamento") # Tupla de activos
}

# Configuración del banco
salario_minimo = 15000
limite_deuda_ingreso = 0.40 # Las deudas no pueden superar el 40% del ingreso
#total_de_deudas = cliente["deudas_actuales"[0]]+cliente["deudas_actuales"[1]]+cliente["deudas_actuales"[2]]
#print(total_de_deudas)

total_deuda = cliente["deudas_actuales"][0] + cliente["deudas_actuales"][1] + cliente["deudas_actuales"][2]


ratio=total_deuda/(cliente["ingresos_mensuales"])



if cliente["historial_crediticio"]==True and (cliente["ingresos_mensuales"]>30000 or len(cliente["propiedades"])>1) and total_deuda< cliente["ingresos_mensuales"]*30/100:
    resultado="PREMIUM"
elif cliente["historial_crediticio"]==True and cliente["ingresos_mensuales"]>salario_minimo and ratio < limite_deuda_ingreso:
    resultado="ESTANDAR"
    
else:
    resultado="RECHAZADO"


#REPORTE FORMATEADO


print(f"REPORTE CLIENTE: {cliente['nombre']}")
print(f"Ingresos Mensuales:  ${cliente['ingresos_mensuales']:,}")
print(f"Total de Deuda:      ${total_deuda:,}")
print(f"Ratio de Deuda:      {ratio:.1%}") # Formato porcentaje
print(f"Propiedades:         {len(cliente['propiedades'])}")
print(f"ESTADO DEL CRÉDITO:  {resultado}")
