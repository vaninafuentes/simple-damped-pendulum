"""
Este módulo define configuraciones por defecto y límites para los parámetros
utilizados en la simulación del péndulo.
"""

# Diccionario con los valores por defecto de la simulación
CONFIGURACION_DEFAULT = {
    "longitud": 1.0,  # Longitud del péndulo en metros
    "masa": 1.0,  # Masa del péndulo en kilogramos
    "gravedad": 9.81,  # Aceleración de la gravedad en m/s²
    "amortiguamiento": 0.0,  # Coeficiente de amortiguamiento (sin unidades)
    "angulo_inicial": 30.0,  # Ángulo inicial en grados
    "dt": 0.02,  # Paso de tiempo en segundos
    "tiempo_total": 20.0  # Duración total de la simulación en segundos
}

# Diccionario con los límites para los sliders de la interfaz
LIMITES_SLIDERS = {
    "longitud": {"min": 0.5, "max": 5.0},  # Longitud en metros
    "gravedad": {"min": 1.0, "max": 20.0},  # Gravedad en m/s²
    "amortiguamiento": {"min": 0.0, "max": 2.0},  # Amortiguamiento (sin unidades)
    "angulo_inicial": {"min": 5.0, "max": 90.0}  # Ángulo inicial en grados
}