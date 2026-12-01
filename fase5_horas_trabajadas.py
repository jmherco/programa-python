"""
Fundamentos de Programación (213022) - Fase 5 - Evaluación Final POA
Problema 5: Horas trabajadas por un equipo durante la semana.

Autor: Juan Manuel Hernández Contreras
Grupo: 213022_1000

Descripción:
    Una matriz registra las horas trabajadas por 4 recursos de lunes a viernes.
    El programa calcula el total semanal de cada recurso y clasifica su jornada:
        - Total > 40 horas  -> "Sobretiempo"
        - Total <= 40 horas -> "Horario estándar"
"""

# Umbral de horas semanales a partir del cual hay sobretiempo (constante)
UMBRAL_HORAS = 40

# Matriz de datos: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
horas_semana = [
    ["Carlos Pérez", 8, 9, 8, 9, 8],      # 42 horas -> Sobretiempo
    ["Laura Gómez", 8, 8, 8, 8, 8],       # 40 horas -> Horario estándar (justo en el umbral)
    ["Andrés Ramírez", 7, 6, 8, 7, 6],    # 34 horas -> Horario estándar
    ["Marta Rojas", 10, 9, 10, 9, 9],     # 47 horas -> Sobretiempo
]


def calcular_jornada(horas_diarias):
    """
    Calcula el total de horas semanales de un recurso y clasifica su jornada.

    Parámetro:
        horas_diarias (list): horas trabajadas de lunes a viernes (valores numéricos).

    Retorna:
        tuple: (total_horas, clasificacion)
    """
    total = 0
    # Estructura de repetición: recorre las horas de cada día
    for horas in horas_diarias:
        total += horas

    # Estructura de control: clasifica según el umbral
    if total > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el informe de cada recurso."""
    print("=" * 62)
    print("INFORME DE HORAS SEMANALES")
    print("=" * 62)
    print(f"{'Recurso':<20}{'Total horas':>12}   {'Clasificación'}")
    print("-" * 62)

    # Estructura de repetición: recorre cada fila (recurso) de la matriz
    for fila in matriz:
        nombre = fila[0]
        horas_diarias = fila[1:]  # Lunes a Viernes
        total, clasificacion = calcular_jornada(horas_diarias)
        print(f"{nombre:<20}{total:>12}   {clasificacion}")

    print("=" * 62)


# Programa principal
if __name__ == "__main__":
    mostrar_informe(horas_semana)
