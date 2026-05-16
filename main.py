"""
Programa principal para la simulación del péndulo TFI.
Conecta todos los módulos: simulador, graficador, animación y controles.
"""
import matplotlib.pyplot as plt
import matplotlib as mpl
mpl.rcParams['figure.facecolor'] = '#1e1e2e'
mpl.rcParams['axes.facecolor'] = '#2a2a3e'
mpl.rcParams['axes.edgecolor'] = '#6c6c8a'
mpl.rcParams['axes.labelcolor'] = '#cdd6f4'
mpl.rcParams['xtick.color'] = '#cdd6f4'
mpl.rcParams['ytick.color'] = '#cdd6f4'
mpl.rcParams['text.color'] = '#cdd6f4'
mpl.rcParams['grid.color'] = '#45475a'
mpl.rcParams['grid.alpha'] = 0.4
mpl.rcParams['legend.facecolor'] = '#313244'
mpl.rcParams['legend.edgecolor'] = '#6c6c8a'
mpl.rcParams['font.family'] = 'monospace'
from simulation.simulador import Simulador
from visualization.graficador import Graficador
from visualization.animacion import Animacion
from visualization.controles import Controles

# Crear la figura principal
fig = plt.figure(figsize=(14, 8))
fig.suptitle("Simulación Péndulo - TFI Física", fontsize=16, fontweight="bold")

# Crear el layout de subplots usando subplot2grid
# Fila 0: animación del péndulo (izquierda) y gráfico de elongación (derecha)
ax_pendulo = plt.subplot2grid((2, 2), (0, 0))
ax_elongacion = plt.subplot2grid((2, 2), (0, 1))

# Fila 1: controles (izquierda) y gráfico de energía (derecha)
ax_energia = plt.subplot2grid((2, 2), (1, 1))

# Crear instancias de las clases principales
simulador = Simulador()
graficador = Graficador(simulador)
animacion = Animacion(simulador, graficador)
controles = Controles(simulador, graficador)

# Configurar la animación del péndulo
animacion.configurar(ax_pendulo)

# Configurar los gráficos
graficador.configurar(ax_elongacion, ax_energia)

# Crear axes para los controles (sliders y botones)
# Espacio reservado en la fila 1, columna 0
# Sliders: altura 0.08, ancho 0.35
ax_slider_longitud = fig.add_axes([0.05, 0.35, 0.35, 0.05])
ax_slider_gravedad = fig.add_axes([0.05, 0.28, 0.35, 0.05])
ax_slider_amortiguamiento = fig.add_axes([0.05, 0.21, 0.35, 0.05])
ax_slider_angulo = fig.add_axes([0.05, 0.14, 0.35, 0.05])

# Botones: altura 0.05, ancho 0.08
ax_boton_inicio = fig.add_axes([0.05, 0.05, 0.08, 0.05])
ax_boton_pausa = fig.add_axes([0.16, 0.05, 0.08, 0.05])
ax_boton_reiniciar = fig.add_axes([0.27, 0.05, 0.08, 0.05])

# Configurar los controles (sliders y botones)
controles.configurar(
    ax_slider_longitud,
    ax_slider_gravedad,
    ax_slider_amortiguamiento,
    ax_slider_angulo,
    ax_boton_inicio,
    ax_boton_pausa,
    ax_boton_reiniciar
)

# Crear la animación
anim = animacion.crear_animacion(fig)

# Ajustar el layout y mostrar la interfaz
plt.subplots_adjust(left=0.18, right=0.95, top=0.92, 
                    bottom=0.15, hspace=0.4, wspace=0.3)
plt.show()