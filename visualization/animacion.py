"""
Este módulo define la clase Animacion, que dibuja la simulación del péndulo
en tiempo real usando matplotlib.animation.
"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from simulation.simulador import Simulador

class Animacion:
    def __init__(self, simulador, graficador=None):
        """
        Inicializa la animación con instancias del simulador y graficador.

        Parámetros:
        - simulador: Instancia de la clase Simulador.
        - graficador: Instancia de la clase Graficador (opcional).
        """
        self.simulador = simulador
        self.graficador = graficador
        self.ax = None
        self.linea_cuerda = None
        self.masa_circulo = None
        self.texto_tiempo = None
        self.texto_periodo = None
        self.texto_elongacion = None

    def configurar(self, ax):
        """
        Configura el espacio de dibujo para la animación del péndulo.

        Parámetros:
        - ax: Axes de matplotlib donde se dibuja la animación.
        """
        self.ax = ax

        # Configurar límites y aspecto del gráfico
        self.ax.set_xlim(-2, 2)
        self.ax.set_ylim(-2, 0.5)
        self.ax.set_aspect("equal")
        self.ax.set_xlabel("x (m)")
        self.ax.set_ylabel("y (m)")
        self.ax.set_title("Simulación del Péndulo")
        self.ax.grid(True, alpha=0.3)

        # Dibujar el punto de pivote
        self.ax.plot(0, 0, "ko", markersize=8, label="Punto de pivote")

        # Inicializar la línea de la cuerda
        self.linea_cuerda, = self.ax.plot([], [], "gray", linewidth=3, label="Cuerda")

        # Inicializar el círculo de la masa
        self.masa_circulo = plt.Circle((0, -self.simulador.pendulo.longitud), 0.1, color="blue", fill=True)
        self.ax.add_patch(self.masa_circulo)

        # Inicializar textos informativos
        self.texto_tiempo = self.ax.text(0.02, 0.95, "", transform=self.ax.transAxes, fontsize=10, verticalalignment="top")
        self.texto_periodo = self.ax.text(0.02, 0.85, "", transform=self.ax.transAxes, fontsize=10, verticalalignment="top")
        self.texto_elongacion = self.ax.text(0.02, 0.75, "", transform=self.ax.transAxes, fontsize=10, verticalalignment="top")

        self.ax.legend(loc="upper right")

    def actualizar_frame(self, frame):
        """
        Actualiza la posición del péndulo en cada frame de la animación.

        Parámetros:
        - frame: Número del frame (no se utiliza directamente, lo proporciona FuncAnimation).

        Retorna:
        - Lista de artistas que se han actualizado.
        """
        # Actualizar el estado del simulador
        self.simulador.actualizar()
        
        # Actualizar los gráficos si el graficador está disponible
        if self.graficador:
            self.graficador.actualizar()

        # Obtener el estado actual del péndulo
        L = self.simulador.pendulo.longitud
        theta = self.simulador.pendulo.theta
        tiempo = self.simulador.pendulo.tiempo

        # Calcular la posición de la masa
        x = L * np.sin(theta)
        y = -L * np.cos(theta)

        # Actualizar la línea de la cuerda
        self.linea_cuerda.set_data([0, x], [0, y])

        # Actualizar la posición del círculo de la masa
        self.masa_circulo.center = (x, y)

        # Actualizar textos informativos
        self.texto_tiempo.set_text(f"Tiempo: {tiempo:.2f} s")
        self.texto_periodo.set_text(f"Período teórico: {self.simulador.pendulo.periodo():.2f} s")
        self.texto_elongacion.set_text(f"Elongación: {np.degrees(theta):.2f}°")

        # Retornar los artistas que se han actualizado
        return [self.linea_cuerda, self.masa_circulo, self.texto_tiempo, self.texto_periodo, self.texto_elongacion]

    def crear_animacion(self, fig):
        """
        Crea y retorna una animación usando FuncAnimation.

        Parámetros:
        - fig: Figure de matplotlib.

        Retorna:
        - Objeto FuncAnimation.
        """
        return animation.FuncAnimation(
            fig, 
            self.actualizar_frame, 
            interval=20,  # Intervalo entre frames en milisegundos
            blit=False,
            repeat=True
        )