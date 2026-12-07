# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación (213022)
# Estudiante: Esneider Ceballos Carvajal
# Problema 1: Nivel de compromiso de sesiones de clientes

# Función para clasificar el nivel de compromiso según duración y clics
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# Matriz inicial con 5 sesiones: [ID del Cliente, Duración en segundos, Número de clics]
sesiones = [
    ["C001", 240, 12],
    ["C002", 45, 9],
    ["C003", 150, 6],
    ["C004", 200, 2],
    ["C005", 180, 8]
]

# Mostrar el informe final
print("--- INFORME DE COMPROMISO DE CLIENTES ---")
for fila in sesiones:
    id_cliente = fila[0]
    duracion = fila[1]
    clics = fila[2]

    resultado = clasificar_compromiso(duracion, clics)
    print("ID del Cliente:", id_cliente, "| Clasificación:", resultado)