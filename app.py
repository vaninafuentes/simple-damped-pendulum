"""
Aplicación web Flask para la simulación del péndulo TFI.
Servidor backend que maneja los cálculos y sirve una interfaz web interactiva.
"""
from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import numpy as np
from physics.pendulo import Pendulo
from config.configuracion import CONFIGURACION_DEFAULT

app = Flask(__name__, template_folder='templates', static_folder='static')
CORS(app)

@app.route('/')
def index():
    """Sirve la página principal."""
    return render_template('index.html')

@app.route('/api/simulate', methods=['POST'])
def simulate():
    """
    Ejecuta una simulación con los parámetros dados.
    
    Parámetros JSON:
    - tipo: 'simple' o 'amortiguado'
    - longitud: longitud del péndulo (m)
    - masa: masa del péndulo (kg)
    - gravedad: aceleración gravitatoria (m/s²)
    - amortiguamiento: coeficiente de amortiguamiento (solo si es amortiguado)
    - angulo_inicial: ángulo inicial (grados)
    - duracion: duración de la simulación (s)
    """
    try:
        data = request.json
        
        tipo = data.get('tipo', 'simple')
        longitud = float(data.get('longitud', 1.0))
        masa = float(data.get('masa', 1.0))
        gravedad = float(data.get('gravedad', 9.81))
        angulo_grados = float(data.get('angulo_inicial', 30))
        duracion = float(data.get('duracion', 10))
        
        # Validaciones
        if longitud <= 0:
            return jsonify({'success': False, 'error': 'La longitud debe ser positiva'}), 400
        if masa <= 0:
            return jsonify({'success': False, 'error': 'La masa debe ser positiva'}), 400
        if gravedad <= 0:
            return jsonify({'success': False, 'error': 'La gravedad debe ser positiva'}), 400
        if abs(angulo_grados) > 90:
            return jsonify({'success': False, 'error': 'El ángulo debe estar entre -90 y 90 grados'}), 400
        
        amortiguamiento = 0
        if tipo == 'amortiguado':
            amortiguamiento = float(data.get('amortiguamiento', 0.1))
            if amortiguamiento < 0:
                return jsonify({'success': False, 'error': 'El amortiguamiento debe ser no negativo'}), 400
        
        # Crear péndulo
        pendulo = Pendulo(
            longitud=longitud,
            masa=masa,
            gravedad=gravedad,
            amortiguamiento=amortiguamiento,
            angulo_inicial=angulo_grados
        )
        
        # Ejecutar simulación
        dt = CONFIGURACION_DEFAULT['dt']
        num_pasos = int(duracion / dt)
        
        tiempos = []
        angulos = []
        angulos_analiticos = []
        velocidades = []
        energias_cineticas = []
        energias_potenciales = []
        energias_totales = []
        
        for i in range(num_pasos):
            t = i * dt
            tiempos.append(float(t))
            angulos.append(float(np.degrees(pendulo.theta)))
            velocidades.append(float(pendulo.omega))
            
            # Calcular solución analítica (válida para ángulos pequeños, sin amortiguamiento)
            if abs(angulo_grados) <= 15 and tipo == 'simple':
                theta_analitica = pendulo.obtener_analitica()
                angulos_analiticos.append(float(np.degrees(theta_analitica)))
            else:
                angulos_analiticos.append(None)
            
            # Calcular energías
            Ec, Ep, Et = pendulo.obtener_energias()
            
            energias_cineticas.append(float(Ec))
            energias_potenciales.append(float(Ep))
            energias_totales.append(float(Et))
            
            pendulo.avanzar(dt)
        
        return jsonify({
            'success': True,
            'tipo': tipo,
            'tiempos': tiempos,
            'angulos': angulos,
            'angulos_analiticos': angulos_analiticos,
            'velocidades': velocidades,
            'energias_cineticas': energias_cineticas,
            'energias_potenciales': energias_potenciales,
            'energias_totales': energias_totales,
            'periodo_teorico': float(pendulo.periodo()),
            'parametros': {
                'longitud': longitud,
                'masa': masa,
                'gravedad': gravedad,
                'amortiguamiento': amortiguamiento,
                'angulo_inicial': angulo_grados
            }
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/pendulum-position', methods=['POST'])
def get_pendulum_position():
    """Calcula la posición del péndulo para un ángulo específico."""
    try:
        data = request.json
        angulo = float(data.get('angulo', 0))
        longitud = float(data.get('longitud', 1.0))
        
        x = longitud * np.sin(angulo)
        y = -longitud * np.cos(angulo)
        
        return jsonify({
            'success': True,
            'x': float(x),
            'y': float(y)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

if __name__ == '__main__':
    print("Servidor Flask iniciado en http://localhost:5000")
    import webbrowser
    webbrowser.open('http://localhost:5000')
    app.run(debug=True, port=5000)
