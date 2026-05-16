"""
Este módulo implementa el método de Runge-Kutta de 4to orden (RK4) para resolver
la ecuación diferencial del péndulo.
"""
from physics.formulas import ecuacion_pendulo

def paso_rk4(theta, omega, dt, g, L, b):
    """
    Realiza un paso del método de Runge-Kutta de 4to orden (RK4) para el péndulo.

    Parámetros:
    - theta: Posición angular actual (en radianes).
    - omega: Velocidad angular actual (en radianes/segundo).
    - dt: Paso de tiempo (en segundos).
    - g: Aceleración de la gravedad (en m/s²).
    - L: Longitud del péndulo (en metros).
    - b: Coeficiente de amortiguamiento.

    Retorna:
    - Nuevo theta (posición angular).
    - Nuevo omega (velocidad angular).
    """
    # Calcular k1 para theta y omega
    k1_theta = omega
    k1_omega = ecuacion_pendulo(theta, omega, g, L, b)

    # Calcular k2 para theta y omega
    k2_theta = omega + 0.5 * dt * k1_omega
    k2_omega = ecuacion_pendulo(theta + 0.5 * dt * k1_theta, omega + 0.5 * dt * k1_omega, g, L, b)

    # Calcular k3 para theta y omega
    k3_theta = omega + 0.5 * dt * k2_omega
    k3_omega = ecuacion_pendulo(theta + 0.5 * dt * k2_theta, omega + 0.5 * dt * k2_omega, g, L, b)

    # Calcular k4 para theta y omega
    k4_theta = omega + dt * k3_omega
    k4_omega = ecuacion_pendulo(theta + dt * k3_theta, omega + dt * k3_omega, g, L, b)

    # Actualizar theta y omega usando los coeficientes de RK4
    nuevo_theta = theta + (dt / 6) * (k1_theta + 2 * k2_theta + 2 * k3_theta + k4_theta)
    nuevo_omega = omega + (dt / 6) * (k1_omega + 2 * k2_omega + 2 * k3_omega + k4_omega)

    return nuevo_theta, nuevo_omega