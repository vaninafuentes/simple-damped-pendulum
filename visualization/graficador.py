"""
Este módulo define la clase Graficador, que dibuja los gráficos de la simulación
del péndulo usando matplotlib.
"""
import matplotlib.pyplot as plt
from simulation.simulador import Simulador
from physics.formulas import solucion_analitica, energia_cinetica, energia_potencial

class Graficador:
    def __init__(self, simulador):
        """
        Inicializa el graficador con una instancia del simulador.

        Parámetros:
        - simulador: Instancia de la clase Simulador.
        """
        self.simulador = simulador
        self.ax_elongacion = None
        self.ax_energia = None
        self.linea_numerica = None
        self.linea_analitica = None
        self.linea_ec = None
        self.linea_ep = None
        self.linea_em = None

    def configurar(self, ax_elongacion, ax_energia):
        """
        Configura los gráficos con sus títulos, etiquetas y leyendas.

        Parámetros:
        - ax_elongacion: Axes de matplotlib para el gráfico de elongación.
        - ax_energia: Axes de matplotlib para el gráfico de energía.
        """
        self.ax_elongacion = ax_elongacion
        self.ax_energia = ax_energia

        # Configurar gráfico de elongación
        self.ax_elongacion.set_xlabel("Tiempo (s)")
        self.ax_elongacion.set_ylabel("Ángulo (radianes)")
        self.ax_elongacion.set_title("Elongación angular: Solución numérica vs. Analítica")
        self.ax_elongacion.grid(True)

        # Inicializar líneas del gráfico de elongación
        self.linea_numerica, = self.ax_elongacion.plot([], [], "b-", label="Solución numérica (RK4)", linewidth=2)
        self.linea_analitica, = self.ax_elongacion.plot([], [], "orange", label="Solución analítica", linewidth=2, linestyle="--")
        self.ax_elongacion.legend(loc="upper right")

        # Configurar gráfico de energía
        self.ax_energia.set_xlabel("Tiempo (s)")
        self.ax_energia.set_ylabel("Energía (J)")
        self.ax_energia.set_title("Energía mecánica en el tiempo")
        self.ax_energia.grid(True)

        # Inicializar líneas del gráfico de energía
        self.linea_ec, = self.ax_energia.plot([], [], "g-", label="Energía cinética", linewidth=2)
        self.linea_ep, = self.ax_energia.plot([], [], "r-", label="Energía potencial", linewidth=2)
        self.linea_em, = self.ax_energia.plot([], [], "b-", label="Energía total", linewidth=2)
        self.ax_energia.legend(loc="upper right")

    def actualizar(self):
        """
        Actualiza los datos de todas las líneas en los gráficos.
        Lee los historiales del péndulo y recalcula las energías.
        """
        # Mostrar solo los últimos 500 puntos para velocidad constante
        MAX_PUNTOS = 500
        tiempos = self.simulador.pendulo.historial_tiempo[-MAX_PUNTOS:]
        thetas = self.simulador.pendulo.historial_theta[-MAX_PUNTOS:]
        omegas = self.simulador.pendulo.historial_omega[-MAX_PUNTOS:]

        # Actualizar línea de la solución numérica
        self.linea_numerica.set_data(tiempos, thetas)

        # Calcular y actualizar línea de la solución analítica
        pendulo = self.simulador.pendulo
        analiticas = [
            solucion_analitica(pendulo.angulo_inicial, pendulo.gravedad, 
                               pendulo.longitud, t) 
            for t in tiempos
        ]
        self.linea_analitica.set_data(tiempos, analiticas)

        # Calcular energías para cada paso de tiempo
        energias_ec = [energia_cinetica(pendulo.masa, pendulo.longitud, w) 
                       for w in omegas]
        energias_ep = [energia_potencial(pendulo.masa, pendulo.gravedad, 
                       pendulo.longitud, t) for t in thetas]
        energias_em = [e1 + e2 for e1, e2 in zip(energias_ec, energias_ep)]

        # Actualizar líneas de energía
        self.linea_ec.set_data(tiempos, energias_ec)
        self.linea_ep.set_data(tiempos, energias_ep)
        self.linea_em.set_data(tiempos, energias_em)

        # Ajustar límites de los ejes automáticamente
        if tiempos:
            self.ax_elongacion.relim()
            self.ax_elongacion.autoscale_view()
            self.ax_energia.relim()
            self.ax_energia.autoscale_view()

    def limpiar(self):
        """
        Borra los datos de todas las líneas en los gráficos.
        """
        self.linea_numerica.set_data([], [])
        self.linea_analitica.set_data([], [])
        self.linea_ec.set_data([], [])
        self.linea_ep.set_data([], [])
        self.linea_em.set_data([], [])
        
        self.ax_elongacion.set_xlim(0, 1)
        self.ax_elongacion.set_ylim(-1, 1)
        self.ax_energia.set_xlim(0, 1)
        self.ax_energia.set_ylim(0, 3)