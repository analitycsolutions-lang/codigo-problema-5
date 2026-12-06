"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 5: Horas trabajadas por un equipo durante la semana

Calcula el total de horas semanales de cada recurso y clasifica
su jornada laboral como "Sobretiempo" u "Horario estándar".
"""

# Constante de negocio: umbral de horas semanales
UMBRAL_HORAS = 40

# Matriz: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
equipo = [
    ["Alejandro mateus",    8, 8, 9, 8, 8],
    ["Carlos Péña",  8, 8, 8, 8, 8],
    ["Laura gomez",   9, 10, 9, 9, 8],
    ["Diego ruiz", 7, 8, 6, 8, 7],
]


def calcular_jornada(fila):
    """
    Recibe la fila de un recurso [nombre, lun, mar, mie, jue, vie].
    Retorna una tupla (total_horas, clasificacion).
    """
    total = 0
    for i in range(1, len(fila)):  # se omite la posición 0 (nombre)
        total = total + fila[i]

    if total > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el informe de cada recurso."""
    print("=" * 62)
    print("      INFORME DE HORAS TRABAJADAS - SEMANA LABORAL")
    print("=" * 62)
    print(f"{'Recurso':<18}{'Total horas':<14}{'Clasificación'}")
    print("-" * 62)

    for fila in matriz:
        total, clasificacion = calcular_jornada(fila)
        print(f"{fila[0]:<18}{total:<14}{clasificacion}")

    print("=" * 62)


# Programa principal
mostrar_informe(equipo)
