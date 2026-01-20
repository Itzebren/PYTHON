# SISTEMA DE ARCHIVOS SIMULADO:
sistema = {
    "usuarios": ["root", "admin", "invitado"],
    "permisos": {
        "root": [7, 7, 7],
        "admin": [7, 5, 5],
        "invitado": [4, 4, 4]
    },
    "logs": [
        ["2023-01-01", "login", "root"],
        ["2023-01-02", "error", "admin"]
    ]
}

# INSTRUCCIONES (Resuelve paso a paso):
# 1. Cambia el segundo permiso del usuario "admin" a 7 (accede directamente).
# 2. Extrae la fecha del ÚLTIMO log registrado a una variable.
# 3. Agrega el usuario "dev" al INICIO de la lista de usuarios.
# 4. (Reto de memoria):
#    - Crea: copia_permisos = sistema["permisos"]
#    - Modifica: copia_permisos["invitado"] = [0, 0, 0]
#    - Imprime: sistema["permisos"]["invitado"]
#    - Pregunta: ¿Cambió el original? (Responde en un comentario)



sistema["permisos"]["admin"][1]=7
print(sistema["permisos"]["admin"])

fecha=sistema["logs"][1][0]
print(fecha)
sistema["usuarios"].insert(0,"dev")
print(sistema["usuarios"])


copia_permisos=sistema["permisos"]
print(copia_permisos)
copia_permisos["invitado"]=[0,0,0]
print(sistema["permisos"]["invitado"])

#Cambio la lista