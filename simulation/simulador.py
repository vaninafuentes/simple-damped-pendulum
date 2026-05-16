"""
Este módulo define la clase Simulador, que conecta la clase Pendulo con la configuración
definida en config/configuracion.py.
"""
import numpy as np
from physics.pendulo import Pendulo
from config.configuracion import CONFIGURACION_DEFAULT

class Simulador:
    def __init__(self):
        """
        Inicializa el simulador con una instancia de Pendulo y los valores por defecto.
        """
        self.pendulo = Pendulo(
            longitud=CONFIGURACION_DEFAULT["longitud"],
            masa=CONFIGURACION_DEFAULT["masa"],
            gravedad=CONFIGURACION_DEFAULT["gravedad"],
            amortiguamiento=CONFIGURACION_DEFAULT["amortiguamiento"],
            angulo_inicial=CONFIGURACION_DEFAULT["angulo_inicial"]
        )
        self.corriendo = False  # Indica si la simulación está en ejecución
        self.pausado = False  # Indica si la simulación está pausada

    def iniciar(self):
        """
        Inicia la simulación.
        """
        self.corriendo = True
        self.pausado = False

    def pausar(self):
        """
        Alterna el estado de pausa de la simulación.
        """
        self.pausado = not self.pausado

    def reiniciar(self):
        """
        Reinicia la simulación y el estado del péndulo.
        """
        self.pendulo.resetear()
        self.corriendo = False
        self.pausado = False

    def actualizar(self):
        """
        Actualiza el estado del péndulo si la simulación está corriendo y no está pausada.
        """
        if self.corriendo and not self.pausado:
            self.pendulo.avanzar(CONFIGURACION_DEFAULT["dt"])

    def actualizar_parametros(self, longitud, gravedad, amortiguamiento, angulo_inicial):
        """
        Actualiza los parámetros del péndulo y reinicia la simulación.

        Parámetros:
        - longitud: Nueva longitud del péndulo (en metros).
        - gravedad: Nueva aceleración de la gravedad (en m/s²).
        - amortiguamiento: Nuevo coeficiente de amortiguamiento.
        - angulo_inicial: Nuevo ángulo inicial (en grados).
        """
        self.pendulo.longitud = longitud
        self.pendulo.gravedad = gravedad
        self.pendulo.amortiguamiento = amortiguamiento
        self.pendulo.angulo_inicial = np.radians(angulo_inicial)  # Convertir a radianes
        self.pendulo.resetear()