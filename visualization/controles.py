"""
Este módulo define la clase Controles, que maneja los sliders y botones
de la interfaz de usuario para controlar la simulación del péndulo.
"""
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button
from simulation.simulador import Simulador
from config.configuracion import CONFIGURACION_DEFAULT, LIMITES_SLIDERS

class Controles:
    def __init__(self, simulador, graficador):
        """
        Inicializa los controles con instancias del simulador y graficador.

        Parámetros:
        - simulador: Instancia de la clase Simulador.
        - graficador: Instancia de la clase Graficador.
        """
        self.simulador = simulador
        self.graficador = graficador
        self.slider_longitud = None
        self.slider_gravedad = None
        self.slider_amortiguamiento = None
        self.slider_angulo = None
        self.boton_inicio = None
        self.boton_pausa = None
        self.boton_reiniciar = None

    def configurar(self, ax_longitud, ax_gravedad, ax_amortiguamiento, 
                   ax_angulo, ax_inicio, ax_pausa, ax_reiniciar):
        """
        Crea los sliders y botones en los axes recibidos.

        Parámetros:
        - ax_longitud: Axes para el slider de longitud.
        - ax_gravedad: Axes para el slider de gravedad.
        - ax_amortiguamiento: Axes para el slider de amortiguamiento.
        - ax_angulo: Axes para el slider de ángulo inicial.
        - ax_inicio: Axes para el botón de inicio.
        - ax_pausa: Axes para el botón de pausa.
        - ax_reiniciar: Axes para el botón de reiniciar.
        """
        # Configurar slider de longitud
        limites_longitud = LIMITES_SLIDERS["longitud"]
        ax_longitud.set_title("Longitud (m)", 
            loc="left", fontsize=9, pad=2)
        self.slider_longitud = Slider(
            ax_longitud, 
            "", 
            limites_longitud["min"], 
            limites_longitud["max"], 
            valinit=CONFIGURACION_DEFAULT["longitud"],
            color="blue"
        )
        self.slider_longitud.on_changed(self._actualizar_parametros)

        # Configurar slider de gravedad
        limites_gravedad = LIMITES_SLIDERS["gravedad"]
        ax_gravedad.set_title("Gravedad (m/s²)", 
            loc="left", fontsize=9, pad=2)
        self.slider_gravedad = Slider(
            ax_gravedad, 
            "", 
            limites_gravedad["min"], 
            limites_gravedad["max"], 
            valinit=CONFIGURACION_DEFAULT["gravedad"],
            color="green"
        )
        self.slider_gravedad.on_changed(self._actualizar_parametros)

        # Configurar slider de amortiguamiento
        limites_amortiguamiento = LIMITES_SLIDERS["amortiguamiento"]
        ax_amortiguamiento.set_title("Amortiguamiento", 
            loc="left", fontsize=9, pad=2)
        self.slider_amortiguamiento = Slider(
            ax_amortiguamiento, 
            "", 
            limites_amortiguamiento["min"], 
            limites_amortiguamiento["max"], 
            valinit=CONFIGURACION_DEFAULT["amortiguamiento"],
            color="red"
        )
        self.slider_amortiguamiento.on_changed(self._actualizar_parametros)

        # Configurar slider de ángulo inicial
        limites_angulo = LIMITES_SLIDERS["angulo_inicial"]
        ax_angulo.set_title("Ángulo inicial (°)", 
            loc="left", fontsize=9, pad=2)
        self.slider_angulo = Slider(
            ax_angulo, 
            "", 
            limites_angulo["min"], 
            limites_angulo["max"], 
            valinit=CONFIGURACION_DEFAULT["angulo_inicial"],
            color="orange"
        )
        self.slider_angulo.on_changed(self._actualizar_parametros)

        # Configurar botones
        # Cambiar colores de los botones para tema oscuro
        self.boton_inicio = Button(ax_inicio, "Inicio", 
            color="#2d5a27", hovercolor="#4a9940")
        self.boton_inicio.label.set_color("white")

        self.boton_pausa = Button(ax_pausa, "Pausa", 
            color="#5a5a1a", hovercolor="#9a9a30")
        self.boton_pausa.label.set_color("white")

        self.boton_reiniciar = Button(ax_reiniciar, "Reiniciar", 
            color="#5a1a1a", hovercolor="#9a3030")
        self.boton_reiniciar.label.set_color("white")
        self.boton_reiniciar.on_clicked(self._reiniciar)

    def _actualizar_parametros(self, val):
        """
        Se llama cuando cambia cualquier slider. Actualiza los parámetros del simulador.

        Parámetros:
        - val: Valor del slider que cambió (proporcionado automáticamente).
        """
        longitud = self.slider_longitud.val
        gravedad = self.slider_gravedad.val
        amortiguamiento = self.slider_amortiguamiento.val
        angulo_inicial = self.slider_angulo.val

        self.simulador.actualizar_parametros(longitud, gravedad, amortiguamiento, angulo_inicial)
        self.graficador.limpiar()

    def _inicio(self, event):
        """
        Manejador del evento del botón de inicio.

        Parámetros:
        - event: Evento del botón (proporcionado automáticamente).
        """
        self.simulador.iniciar()

    def _pausa(self, event):
        """
        Manejador del evento del botón de pausa.

        Parámetros:
        - event: Evento del botón (proporcionado automáticamente).
        """
        self.simulador.pausar()

    def _reiniciar(self, event):
        """
        Manejador del evento del botón de reiniciar.

        Parámetros:
        - event: Evento del botón (proporcionado automáticamente).
        """
        self.simulador.reiniciar()
        self.graficador.limpiar()
        
        # Resetear sliders a valores por defecto
        self.slider_longitud.reset()
        self.slider_gravedad.reset()
        self.slider_amortiguamiento.reset()
        self.slider_angulo.reset()