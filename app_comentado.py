# ========================================
# APLICACIÓN WEB FLASK - SIMULACIÓN DEL PÉNDULO
# ========================================
# 
# DESCRIPCIÓN:
# Servidor backend que maneja:
#   - Cálculos físicos del péndulo
#   - API REST para simulaciones
#   - Servicio de interfaz web interactiva
#
# AUTOR: TFI Física - Ingeniería en Informática
# ========================================

# Importar librerías necesarias
from flask import Flask, render_template, jsonify, request  # Framework web y manejo de peticiones HTTP
from flask_cors import CORS                                 # Permitir peticiones desde otros dominios (CORS)
import numpy as np                                           # Operaciones numéricas y arrays
from physics.pendulo import Pendulo                          # Clase del péndulo con simulación
from config.configuracion import CONFIGURACION_DEFAULT       # Parámetros de configuración por defecto

# ========================================
# INICIALIZAR APLICACIÓN FLASK
# ========================================
# Flask es un microframework web que maneja las peticiones HTTP
app = Flask(__name__, template_folder='templates', static_folder='static')
CORS(app)  # Habilitar CORS para acceso desde el navegador (evita errores de origen cruzado)

# ========================================
# RUTAS DE LA API
# ========================================

@app.route('/')
def index():
    """
    Ruta principal: Sirve la página HTML de la interfaz.
    
    Método: GET
    Retorna: archivo HTML (index.html) que contiene la interfaz web
    """
    return render_template('index.html')

@app.route('/api/simulate', methods=['POST'])
def simulate():
    """
    Ruta para ejecutar una simulación del péndulo.
    
    Método: POST
    
    ENTRADA (JSON):
        - tipo: 'simple' o 'amortiguado' (tipo de péndulo)
        - longitud: longitud del péndulo (m)
        - masa: masa del péndulo (kg)
        - gravedad: aceleración gravitatoria (m/s²)
        - amortiguamiento: coeficiente de amortiguamiento (solo si tipo='amortiguado')
        - angulo_inicial: ángulo inicial (grados)
        - duracion: duración de la simulación (s)
    
    SALIDA (JSON):
        {
            'success': True/False,
            'tiempos': [array de tiempos],
            'angulos': [array de ángulos en grados],
            'angulos_analiticos': [array de ángulos teóricos (si aplica)],
            'velocidades': [array de velocidades angulares],
            'energias_cineticas': [array de Ec],
            'energias_potenciales': [array de Ep],
            'energias_totales': [array de E_total],
            'periodo_teorico': período del péndulo,
            'parametros': {...}
        }
    """
    try:
        # Obtener datos JSON de la petición
        data = request.json
        
        # Extraer parámetros de entrada con valores por defecto
        tipo = data.get('tipo', 'simple')
        longitud = float(data.get('longitud', 1.0))
        masa = float(data.get('masa', 1.0))
        gravedad = float(data.get('gravedad', 9.81))
        angulo_grados = float(data.get('angulo_inicial', 30))
        duracion = float(data.get('duracion', 10))
        
        # ========================================
        # VALIDACIONES DE ENTRADA
        # ========================================
        # Verificar que los valores sean físicamente válidos
        if longitud <= 0:
            return jsonify({'success': False, 'error': 'La longitud debe ser positiva'}), 400
        if masa <= 0:
            return jsonify({'success': False, 'error': 'La masa debe ser positiva'}), 400
        if gravedad <= 0:
            return jsonify({'success': False, 'error': 'La gravedad debe ser positiva'}), 400
        if abs(angulo_grados) > 90:
            return jsonify({'success': False, 'error': 'El ángulo debe estar entre -90 y 90 grados'}), 400
        
        # Validar parámetro de amortiguamiento (solo si es péndulo amortiguado)
        amortiguamiento = 0
        if tipo == 'amortiguado':
            amortiguamiento = float(data.get('amortiguamiento', 0.1))
            if amortiguamiento < 0:
                return jsonify({'success': False, 'error': 'El amortiguamiento debe ser no negativo'}), 400
        
        # ========================================
        # CREAR INSTANCIA DEL PÉNDULO
        # ========================================
        # Inicializar objeto Péndulo con los parámetros validados
        pendulo = Pendulo(
            longitud=longitud,
            masa=masa,
            gravedad=gravedad,
            amortiguamiento=amortiguamiento,
            angulo_inicial=angulo_grados
        )
        
        # ========================================
        # EJECUTAR SIMULACIÓN
        # ========================================
        # Configurar parámetros de la simulación
        dt = CONFIGURACION_DEFAULT['dt']  # Intervalo de tiempo (típicamente 0.02s)
        num_pasos = int(duracion / dt)    # Número total de pasos a simular
        
        # Listas para almacenar resultados en cada paso
        tiempos = []                       # Tiempos
        angulos = []                       # Ángulos simulados (numéricos)
        angulos_analiticos = []            # Ángulos teóricos (solo ángulos pequeños, sin amortiguamiento)
        velocidades = []                   # Velocidades angulares
        energias_cineticas = []            # Energías cinéticas
        energias_potenciales = []          # Energías potenciales
        energias_totales = []              # Energías totales
        
        # Bucle principal: ejecutar la simulación paso a paso
        for i in range(num_pasos):
            # Calcular tiempo actual
            t = i * dt
            tiempos.append(float(t))
            
            # Guardar valores actuales del péndulo
            angulos.append(float(np.degrees(pendulo.theta)))    # Convertir radianes a grados
            velocidades.append(float(pendulo.omega))
            
            # Calcular solución analítica (válida solo para ángulos pequeños sin amortiguamiento)
            # Aproximación: θ(t) = θ₀ * cos(√(g/L) * t)
            if abs(angulo_grados) <= 15 and tipo == 'simple':
                theta_analitica = pendulo.obtener_analitica()
                angulos_analiticos.append(float(np.degrees(theta_analitica)))
            else:
                # Si no cumple condiciones, agregar None
                angulos_analiticos.append(None)
            
            # Calcular energías del sistema
            # Ec = ½m(Lω)²
            # Ep = mgL(1 - cos(θ))
            # E_total = Ec + Ep
            Ec, Ep, Et = pendulo.obtener_energias()
            
            energias_cineticas.append(float(Ec))
            energias_potenciales.append(float(Ep))
            energias_totales.append(float(Et))
            
            # Avanzar la simulación un paso de tiempo usando RK4
            # Este método resuelve el sistema de EDOs:
            # dθ/dt = ω
            # dω/dt = -(g/L)sin(θ) - b*ω
            pendulo.avanzar(dt)
        
        # ========================================
        # PREPARAR Y RETORNAR RESULTADO
        # ========================================
        return jsonify({
            'success': True,
            'tipo': tipo,
            'tiempos': tiempos,                           # Eje X para gráficos
            'angulos': angulos,                           # Ángulos numéricos (eje Y)
            'angulos_analiticos': angulos_analiticos,     # Ángulos teóricos (para comparación)
            'velocidades': velocidades,                   # Velocidad angular (eje Y)
            'energias_cineticas': energias_cineticas,     # Ec (eje Y)
            'energias_potenciales': energias_potenciales, # Ep (eje Y)
            'energias_totales': energias_totales,         # E_total (eje Y)
            'periodo_teorico': float(pendulo.periodo()),  # Período teórico T = 2π√(L/g)
            'parametros': {
                'longitud': longitud,
                'masa': masa,
                'gravedad': gravedad,
                'amortiguamiento': amortiguamiento,
                'angulo_inicial': angulo_grados
            }
        })
    
    except Exception as e:
        # Si hay error, retornar mensaje de error
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/pendulum-position', methods=['POST'])
def get_pendulum_position():
    """
    Ruta auxiliar para calcular la posición cartesiana del péndulo.
    
    ENTRADA (JSON):
        - angulo: ángulo en radianes
        - longitud: longitud del péndulo (m)
    
    SALIDA (JSON):
        {
            'success': True/False,
            'x': posición horizontal,
            'y': posición vertical
        }
    """
    try:
        data = request.json
        angulo = float(data.get('angulo', 0))
        longitud = float(data.get('longitud', 1.0))
        
        # Convertir coordenadas polares a cartesianas
        # x = L * sin(θ)
        # y = -L * cos(θ)  (negativo porque Y aumenta hacia abajo en pantalla)
        x = longitud * np.sin(angulo)
        y = -longitud * np.cos(angulo)
        
        return jsonify({
            'success': True,
            'x': float(x),
            'y': float(y)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

# ========================================
# PUNTO DE ENTRADA
# ========================================
if __name__ == '__main__':
    print("=" * 50)
    print("Servidor Flask iniciado")
    print("Accede a: http://localhost:5000")
    print("Presiona Ctrl+C para detener el servidor")
    print("=" * 50)
    
    # Intentar abrir el navegador automáticamente
    import webbrowser
    webbrowser.open('http://localhost:5000')
    
    # Iniciar servidor Flask en modo debug (para desarrollo)
    # debug=True: recargar automáticamente si hay cambios en el código
    # port=5000: puerto donde escuchará
    app.run(debug=True, port=5000)
