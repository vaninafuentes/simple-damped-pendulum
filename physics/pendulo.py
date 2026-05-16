"""
Este módulo define la clase Pendulo, que modela un péndulo simple o amortiguado
utilizando las funciones de physics/formulas.py y numerics/rk4.py.
"""
import numpy as np
from physics.formulas import energia_cinetica, energia_potencial, energia_total, solucion_analitica, periodo_teorico
from numerics.rk4 import paso_rk4

class Pendulo:
    def __init__(self, longitud, masa, gravedad, amortiguamiento, angulo_inicial):
        """
        Inicializa un péndulo con los parámetros dados.

        Parámetros:
        - longitud: Longitud del péndulo (en metros).
        - masa: Masa del péndulo (en kilogramos).
        - gravedad: Aceleración de la gravedad (en m/s²).
        - amortiguamiento: Coeficiente de amortiguamiento.
        - angulo_inicial: Ángulo inicial (en grados).
        """
        self.longitud = longitud
        self.masa = masa
        self.gravedad = gravedad
        self.amortiguamiento = amortiguamiento
        self.angulo_inicial = np.radians(angulo_inicial)  # Convertir a radianes
        self.theta = self.angulo_inicial
        self.omega = 0
        self.tiempo = 0
        self.historial_theta = []
        self.historial_omega = []
        self.historial_tiempo = []

    def avanzar(self, dt):
        """
        Avanza el estado del péndulo un paso de tiempo usando RK4.

        Parámetros:
        - dt: Paso de tiempo (en segundos).
        """
        self.theta, self.omega = paso_rk4(self.theta, self.omega, dt, self.gravedad, self.longitud, self.amortiguamiento)
        self.tiempo += dt
        self.historial_theta.append(self.theta)
        self.historial_omega.append(self.omega)
        self.historial_tiempo.append(self.tiempo)

    def obtener_energias(self):
        """
        Calcula las energías cinética, potencial y mecánica total.

        Retorna:
        - Ec: Energía cinética (en julios).
        - Ep: Energía potencial (en julios).
        - Em: Energía mecánica total (en julios).
        """
        Ec = energia_cinetica(self.masa, self.longitud, self.omega)
        Ep = energia_potencial(self.masa, self.gravedad, self.longitud, self.theta)
        Em = energia_total(Ec, Ep)
        return Ec, Ep, Em

    def obtener_analitica(self):
        """
        Calcula el ángulo analítico para el tiempo actual.

        Retorna:
        - Ángulo analítico (en radianes).
        """
        return solucion_analitica(self.angulo_inicial, self.gravedad, self.longitud, self.tiempo)

    def resetear(self):
        """
        Resetea el péndulo a su estado inicial.
        """
        self.theta = self.angulo_inicial
        self.omega = 0
        self.tiempo = 0
        self.historial_theta.clear()
        self.historial_omega.clear()
        self.historial_tiempo.clear()

    def periodo(self):
        """
        Calcula el período teórico del péndulo.

        Retorna:
        - Período teórico (en segundos).
        """
        return periodo_teorico(self.gravedad, self.longitud)