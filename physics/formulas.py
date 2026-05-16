"""
Este módulo contiene funciones para calcular fórmulas físicas relacionadas con el péndulo.
"""
import numpy as np

def ecuacion_pendulo(theta, omega, g, L, b):
    """
    Calcula la aceleración angular del péndulo.

    Parámetros:
    - theta: Ángulo (en radianes).
    - omega: Velocidad angular (en radianes/segundo).
    - g: Aceleración de la gravedad (en m/s²).
    - L: Longitud del péndulo (en metros).
    - b: Coeficiente de amortiguamiento.

    Retorna:
    - Aceleración angular (en radianes/segundo²).
    """
    return -(g / L) * np.sin(theta) - b * omega

def solucion_analitica(theta0, g, L, t):
    """
    Calcula el ángulo del péndulo para ángulos pequeños usando la solución analítica.

    Parámetros:
    - theta0: Ángulo inicial (en radianes).
    - g: Aceleración de la gravedad (en m/s²).
    - L: Longitud del péndulo (en metros).
    - t: Tiempo (en segundos).

    Retorna:
    - Ángulo (en radianes).
    """
    return theta0 * np.cos(np.sqrt(g / L) * t)

def energia_cinetica(m, L, omega):
    """
    Calcula la energía cinética del péndulo.

    Parámetros:
    - m: Masa del péndulo (en kilogramos).
    - L: Longitud del péndulo (en metros).
    - omega: Velocidad angular (en radianes/segundo).

    Retorna:
    - Energía cinética (en julios).
    """
    return 0.5 * m * (L * omega) ** 2

def energia_potencial(m, g, L, theta):
    """
    Calcula la energía potencial del péndulo.

    Parámetros:
    - m: Masa del péndulo (en kilogramos).
    - g: Aceleración de la gravedad (en m/s²).
    - L: Longitud del péndulo (en metros).
    - theta: Ángulo (en radianes).

    Retorna:
    - Energía potencial (en julios).
    """
    return m * g * L * (1 - np.cos(theta))

def energia_total(Ec, Ep):
    """
    Calcula la energía mecánica total del péndulo.

    Parámetros:
    - Ec: Energía cinética (en julios).
    - Ep: Energía potencial (en julios).

    Retorna:
    - Energía mecánica total (en julios).
    """
    return Ec + Ep

def periodo_teorico(g, L):
    """
    Calcula el período teórico del péndulo para ángulos pequeños.

    Parámetros:
    - g: Aceleración de la gravedad (en m/s²).
    - L: Longitud del péndulo (en metros).

    Retorna:
    - Período teórico (en segundos).
    """
    return 2 * np.pi * np.sqrt(L / g)