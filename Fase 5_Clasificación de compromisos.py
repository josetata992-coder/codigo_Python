# --------------------------------------------
# Problema 1: Clasificación de compromiso
# --------------------------------------------
# José Gabriel Sierra
# FUNDAMENTOS DE PROGRAMACIÓN
# Código: 213022_101

# Matriz con los datos:
# [ID Cliente, Duración (segundos), Eventos Clics]

sesiones = [
    ["C01", 240, 10],
    ["C02", 45, 2],
    ["C03", 120, 5],
    ["C04", 200, 9],
    ["C05", 80, 2]
]


def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# Informe final
print("INFORME DE COMPROMISO DE SESIONES")
print("---------------------------------")

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente, "- Clasificación:", clasificacion)