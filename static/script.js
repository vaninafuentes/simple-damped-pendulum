// ========================================
// SIMULACIÓN DEL PÉNDULO - VERSIÓN WEB
// ========================================
// Variables globales para almacenar datos de la simulación
let datosSimulacion = null;  // Datos obtenidos de la API (tiempos, ángulos, velocidades, energías)
let indiceAnimacion = 0;     // Índice actual en la animación del péndulo
let animacionEnCurso = false; // Bandera para indicar si se está animando
let canvas, ctx;              // Elemento canvas y contexto 2D para dibujar
let parametrosSim = {};       // Parámetros usados en la última simulación

// ========================================
// INICIALIZACIÓN: Se ejecuta cuando el DOM está completamente cargado
// ========================================
document.addEventListener('DOMContentLoaded', function() {
    // Obtener referencias a elementos HTML del DOM
    // canvas: elemento donde dibujaremos el péndulo
    // ctx: contexto 2D para realizar operaciones de dibujo
    canvas = document.getElementById('canvas-pendulo');
    ctx = canvas.getContext('2d');
    
    // Obtener referencias a controles de la interfaz
    const radioBotones = document.getElementsByName('tipo');        // Botones radio: Simple/Amortiguado
    const btnSimular = document.getElementById('btn-simular');       // Botón para ejecutar simulación
    const btnReset = document.getElementById('btn-reset');           // Botón para reiniciar
    const grupoAmortiguamiento = document.getElementById('grupo-amortiguamiento'); // Grupo de amortiguamiento (se muestra solo si es amortiguado)
    
    // ========================================
    // ASOCIAR EVENTOS A ELEMENTOS
    // ========================================
    // Evento: cambio de tipo de péndulo (simple/amortiguado)
    radioBotones.forEach(radio => {
        radio.addEventListener('change', (e) => {
            if (e.target.value === 'amortiguado') {
                grupoAmortiguamiento.style.display = 'block';
            } else {
                grupoAmortiguamiento.style.display = 'none';
            }
        });
    });
    
    // Botones principales
    btnSimular.addEventListener('click', ejecutarSimulacion);  // Ejecutar simulación al hacer clic
    btnReset.addEventListener('click', reiniciar);             // Reiniciar al hacer clic
    
    // Evento: redimensionamiento de ventana
    window.addEventListener('resize', redimensionarCanvas);
    redimensionarCanvas();
});

// ========================================
// FUNCIONES DE UTILIDAD
// ========================================

/**
 * Redimensiona el canvas si hay datos de simulación
 * Se ejecuta cuando la ventana cambia de tamaño
 */
function redimensionarCanvas() {
    if (datosSimulacion && indiceAnimacion > 0) {
        dibujarPendulo(indiceAnimacion - 1);
    }
}

/**
 * Obtiene el tipo de péndulo seleccionado (simple o amortiguado)
 * @returns {string} 'simple' o 'amortiguado'
 */
function getTipo() {
    const radioBotones = document.getElementsByName('tipo');
    for (let radio of radioBotones) {
        if (radio.checked) return radio.value;
    }
    return 'simple';
}

/**
 * Muestra un mensaje de estado con el formato especificado
 * @param {string} mensaje - Texto a mostrar
 * @param {string} tipo - Tipo de mensaje: 'loading', 'success', 'error', 'info'
 */
function showStatus(mensaje, tipo) {
    const status = document.getElementById('status');
    status.textContent = mensaje;
    status.className = `status ${tipo}`;
}

// ========================================
// FUNCIÓN PRINCIPAL: EJECUTAR SIMULACIÓN
// ========================================
/**
 * Ejecuta la simulación enviando parámetros al servidor
 * Realiza una petición POST a /api/simulate
 * Recibe datos de tiempos, ángulos, velocidades y energías
 * Genera gráficos y anima la simulación
 */
async function ejecutarSimulacion() {
    try {
        // Mostrar estado de carga y desabilitar botón
        showStatus('Ejecutando simulación...', 'loading');
        const btnSimular = document.getElementById('btn-simular');
        btnSimular.disabled = true;
        
        // Construir objeto con los parámetros de la simulación
        const parametros = {
            tipo: getTipo(),
            longitud: parseFloat(document.getElementById('longitud').value),
            masa: parseFloat(document.getElementById('masa').value),
            gravedad: parseFloat(document.getElementById('gravedad').value),
            amortiguamiento: parseFloat(document.getElementById('amortiguamiento').value),
            angulo_inicial: parseFloat(document.getElementById('angulo_inicial').value),
            duracion: parseFloat(document.getElementById('duracion').value)
        };
        
        // Enviar petición POST al servidor con los parámetros
        const response = await fetch('/api/simulate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(parametros)
        });
        
        // Verificar que la respuesta sea correcta (estado 200)
        if (!response.ok) {
            throw new Error(`Error: ${response.statusText}`);
        }
        
        // Parsear la respuesta JSON
        const resultado = await response.json();
        
        // Verificar que la simulación fue exitosa
        if (!resultado.success) {
            throw new Error(resultado.error);
        }
        
        // Guardar datos de la simulación para usar en gráficos y animación
        datosSimulacion = resultado;
        parametrosSim = parametros;
        
        showStatus('Simulación completada. Generando gráficos...', 'loading');
        
        // Generar gráficos Plotly
        generarGraficos();
        
        // Iniciar animación del péndulo
        indiceAnimacion = 0;  // Comenzar desde el primer fotograma
        animarSimulacion();    // Iniciar bucle de animación
        
        showStatus('¡Simulación lista!', 'success');
        
    } catch (error) {
        // Mostrar error si algo falla
        showStatus(`Error: ${error.message}`, 'error');
        console.error('Error en simulación:', error);
    } finally {
        // Siempre habilitar el botón al terminar (sea éxito o error)
        document.getElementById('btn-simular').disabled = false;
    }
}

// ========================================
// FUNCIÓN: ANIMAR SIMULACIÓN
// ========================================
/**
 * Anima la simulación dibujando el péndulo en cada fotograma
 * Usa setTimeout para controlar la velocidad (50ms entre fotogramas)
 * Aproximadamente 20 fotogramas por segundo
 */
function animarSimulacion() {
    if (!datosSimulacion) return;
    
    animacionEnCurso = true;
    
    // Función interna recursiva que dibuja cada fotograma
    function animar() {
        // Detener si no hay datos o alcanzamos el final
        if (!datosSimulacion || indiceAnimacion >= datosSimulacion.tiempos.length) {
            animacionEnCurso = false;
            return;
        }
        
        // Dibujar péndulo y actualizar información
        dibujarPendulo(indiceAnimacion);
        actualizarInfo(indiceAnimacion);
        indiceAnimacion++;
        
        // Llamar recursivamente cada 50ms (20 fps)
        setTimeout(animar, 50);
    }
    
    // Iniciar la animación
    animar();
}

// ========================================
// FUNCIÓN: DIBUJAR PÉNDULO EN CANVAS
// ========================================
/**
 * Dibuja el péndulo en el canvas en una posición específica (índice)
 * Incluye: pivote, masa, línea, marcos de referencia, información de tiempo
 * @param {number} indice - Índice en los arrays de datos
 */
function dibujarPendulo(indice) {
    // Validación: verificar que todos los elementos necesarios existan
    if (!canvas || !ctx || !datosSimulacion) return;
    
    // Dimensiones y posiciones del canvas
    const w = canvas.width;       // Ancho del canvas
    const h = canvas.height;      // Alto del canvas
    const pivotX = w / 2;         // Centro horizontal (punto de pivote)
    const pivotY = h / 4;         // Un cuarto de altura (punto de pivote)
    const padding = 40;           // Espacio alrededor del área de dibujo
    
    // Limpiar canvas con fondo gris claro
    ctx.fillStyle = '#f5f5f5';
    ctx.fillRect(0, 0, w, h);
    
    // Obtener datos del índice actual
    const angulo = datosSimulacion.angulos[indice] * Math.PI / 180;  // Convertir grados a radianes
    const longitud = parametrosSim.longitud || 1;                    // Longitud del péndulo en metros
    const maxLongitud = (w - 2 * padding) / 2.5;                     // Máxima longitud disponible en pixels
    const escala = maxLongitud / longitud;                           // Factor de conversión metros a pixels
    
    // Calcular posición de la masa usando trigonometría
    // x = x_pivot + L * sin(θ)   (desplazamiento horizontal)
    // y = y_pivot + L * cos(θ)   (desplazamiento vertical)
    const x = pivotX + escala * longitud * Math.sin(angulo);
    const y = pivotY + escala * longitud * Math.cos(angulo);
    
    // Dibujar marco de referencia alrededor del área de dibujo
    ctx.strokeStyle = '#e0e0e0';
    ctx.lineWidth = 1;
    ctx.strokeRect(padding, padding, w - 2*padding, h - 2*padding);
    
    // Línea punteada vertical de referencia (posición de equilibrio)
    ctx.strokeStyle = '#d0d0d0';
    ctx.lineWidth = 1;
    ctx.setLineDash([3, 3]);  // Patrón punteado: 3px línea, 3px espacio
    ctx.beginPath();
    ctx.moveTo(pivotX, pivotY);
    ctx.lineTo(pivotX, h - padding);
    ctx.stroke();
    ctx.setLineDash([]);       // Volver a línea sólida
    
    // Dibujar línea del péndulo (varilla)
    ctx.strokeStyle = '#34495e';
    ctx.lineWidth = 3;
    ctx.lineCap = 'round';  // Extremos redondeados
    ctx.beginPath();
    ctx.moveTo(pivotX, pivotY);  // Desde el pivote
    ctx.lineTo(x, y);             // Hasta la masa
    ctx.stroke();
    
    // === Dibujar PIVOTE (punto de rotación) ===
    // Crear gradiente radial para efecto 3D
    const pivotGradient = ctx.createRadialGradient(pivotX, pivotY, 0, pivotX, pivotY, 10);
    pivotGradient.addColorStop(0, '#2ecc71');  // Verde claro en el centro
    pivotGradient.addColorStop(1, '#27ae60');  // Verde oscuro en los bordes
    ctx.fillStyle = pivotGradient;
    ctx.beginPath();
    ctx.arc(pivotX, pivotY, 8, 0, 2 * Math.PI);  // Círculo de radio 8px
    ctx.fill();
    ctx.strokeStyle = '#1e8449';
    ctx.lineWidth = 2;
    ctx.stroke();
    
    // === Dibujar MASA (el péndulo) ===
    // Gradiente radial para dar volumen
    const massGradient = ctx.createRadialGradient(x - 3, y - 3, 0, x, y, 15);
    massGradient.addColorStop(0, '#ff6b6b');  // Rojo claro en el centro
    massGradient.addColorStop(1, '#e74c3c');  // Rojo oscuro en los bordes
    ctx.fillStyle = massGradient;
    ctx.beginPath();
    ctx.arc(x, y, 14, 0, 2 * Math.PI);  // Círculo de radio 14px
    ctx.fill();
    ctx.strokeStyle = '#c0392b';
    ctx.lineWidth = 2;
    ctx.stroke();
    
    // === Información de tiempo y ángulo ===
    const tiempo = datosSimulacion.tiempos[indice];
    ctx.fillStyle = '#2c3e50';
    ctx.font = 'bold 16px sans-serif';
    ctx.fillText(`t = ${tiempo.toFixed(2)}s`, 15, 30);
    ctx.font = '14px sans-serif';
    ctx.fillText(`θ = ${datosSimulacion.angulos[indice].toFixed(1)}°`, 15, 50);
}

/**
 * Actualiza los valores mostrados de ángulo, velocidad y energía
 * Se llama en cada fotograma de la animación
 * @param {number} indice - Índice del fotograma actual
 */
function actualizarInfo(indice) {
    if (!datosSimulacion) return;
    
    // Obtener valores del índice actual
    const angulo = datosSimulacion.angulos[indice];              // Ángulo en grados
    const velocidad = datosSimulacion.velocidades[indice];       // Velocidad angular en rad/s
    const energia = datosSimulacion.energias_totales[indice];    // Energía total en Julios
    
    // Actualizar elementos HTML con los valores
    document.getElementById('info-angulo').textContent = angulo.toFixed(2);
    document.getElementById('info-velocidad').textContent = velocidad.toFixed(2);
    document.getElementById('info-energia').textContent = energia.toFixed(4);
}

// ========================================
// FUNCIÓN: GENERAR GRÁFICOS CON PLOTLY
// ========================================
/**
 * Genera 4 gráficos interactivos usando la librería Plotly.js
 * 1. Ángulo vs Tiempo (Numérica vs Analítica)
 * 2. Energía vs Tiempo (Cinética, Potencial, Total)
 * 3. Velocidad Angular vs Tiempo
 * 4. Diagrama de Fases (Ángulo vs Velocidad Angular)
 */
function generarGraficos() {
    if (!datosSimulacion) return;
    
    const data = datosSimulacion;  // Alias para acceder más fácilmente a los datos
    
    // Configuración común para todos los gráficos
    const plotConfig = {
        responsive: true,    // Se adapta al tamaño del contenedor
        displayModeBar: false // Ocultar barra de herramientas de Plotly
    };
    
    // Configuración de layout común (estilos)
    const layoutConfig = {
        plot_bgcolor: '#ffffff',              // Fondo del área de gráfico
        paper_bgcolor: '#ffffff',             // Fondo del papel
        font: { color: '#2c3e50', family: 'sans-serif' },  // Fuente
        margin: { l: 60, r: 30, t: 30, b: 50 },  // Márgenes
        hovermode: 'closest'                  // Mostrar datos al pasar el cursor
    };
    
    // ========================================
    // GRÁFICO 1: ÁNGULO vs TIEMPO
    // ========================================
    // Traza 1: Solución numérica (calculada con RK4)
    const traces_angulo = [{
        x: data.tiempos,                          // Eje X: tiempo en segundos
        y: data.angulos,                          // Eje Y: ángulo en grados
        mode: 'lines',                             // Mostrar como línea continua
        name: 'Solución Numérica (RK4)',           // Nombre para la leyenda
        line: { color: '#3498db', width: 2 }      // Azul, ancho 2px
    }];
    
    // Traza 2: Solución analítica (solo para ángulos pequeños sin amortiguamiento)
    if (data.angulos_analiticos && data.angulos_analiticos.some(a => a !== null)) {
        traces_angulo.push({
            x: data.tiempos,                          // Eje X: tiempo en segundos
            y: data.angulos_analiticos,               // Eje Y: ángulo teórico
            mode: 'lines',                             // Mostrar como línea continua
            name: 'Solución Analítica',                // Nombre para la leyenda
            line: { color: '#e74c3c', width: 2, dash: 'dash' }  // Rojo, punteada
        });
    }
    
    // Crear gráfico de ángulo vs tiempo
    Plotly.newPlot('graph-angulo', traces_angulo, {
        ...layoutConfig,
        xaxis: { title: 'Tiempo (s)' },
        yaxis: { title: 'Ángulo (grados)' }
    }, plotConfig);
    
    // ========================================
    // GRÁFICO 2: ENERGÍA vs TIEMPO
    // ========================================
    // Muestra la evolución de energía cinética, potencial y total
    Plotly.newPlot('graph-energia', [
        {
            x: data.tiempos,                       // Eje X: tiempo
            y: data.energias_cineticas,            // Eje Y: energía cinética (Ec = ½m(Lω)²)
            name: 'Ec (Cinética)',                  // Energía debida al movimiento
            line: { color: '#e74c3c', width: 2 }   // Rojo
        },
        {
            x: data.tiempos,                       // Eje X: tiempo
            y: data.energias_potenciales,          // Eje Y: energía potencial (Ep = mgL(1-cos θ))
            name: 'Ep (Potencial)',                 // Energía debida a la altura
            line: { color: '#27ae60', width: 2 }   // Verde
        },
        {
            x: data.tiempos,                       // Eje X: tiempo
            y: data.energias_totales,              // Eje Y: energía total (E = Ec + Ep)
            name: 'E (Total)',                     // Suma de ambas energías
            line: { color: '#f39c12', width: 2, dash: 'dash' }  // Naranja, punteada
        }
    ], {
        ...layoutConfig,
        xaxis: { title: 'Tiempo (s)' },
        yaxis: { title: 'Energía (J)' }
    }, plotConfig);
    
    // ========================================
    // GRÁFICO 3: VELOCIDAD ANGULAR vs TIEMPO
    // ========================================
    // Muestra cómo cambia la velocidad angular a lo largo del tiempo
    Plotly.newPlot('graph-velocidad', [{
        x: data.tiempos,                       // Eje X: tiempo en segundos
        y: data.velocidades,                   // Eje Y: velocidad angular en rad/s
        mode: 'lines',                         // Mostrar como línea continua
        line: { color: '#9b59b6', width: 2 }   // Púrpura
    }], {
        ...layoutConfig,
        xaxis: { title: 'Tiempo (s)' },
        yaxis: { title: 'Velocidad (rad/s)' }
    }, plotConfig);
    
    // ========================================
    // GRÁFICO 4: DIAGRAMA DE FASES
    // ========================================
    // Muestra la relación entre ángulo y velocidad angular
    // Forma de órbita que representa el movimiento del sistema
    Plotly.newPlot('graph-fase', [{
        x: data.angulos.map(a => a * Math.PI / 180),  // Convertir ángulos a radianes
        y: data.velocidades,                           // Velocidad angular
        mode: 'lines',                                  // Mostrar como línea continua
        line: { color: '#3498db', width: 2 }           // Azul
    }], {
        ...layoutConfig,
        xaxis: { title: 'Ángulo (rad)' },
        yaxis: { title: 'Velocidad (rad/s)' }
    }, plotConfig);
}

// ========================================
// FUNCIÓN: REINICIAR SIMULACIÓN
// ========================================
/**
 * Limpia todos los datos y gráficos de la simulación anterior
 * Vuelve la interfaz al estado inicial
 */
function reiniciar() {
    // Limpiar variables globales
    datosSimulacion = null;        // Eliminar datos de simulación
    parametrosSim = {};             // Limpiar parámetros
    indiceAnimacion = 0;            // Resetear índice de animación
    animacionEnCurso = false;       // Detener animación
    
    // Limpiar canvas
    if (ctx && canvas) {
        // Llenар fondo gris claro
        ctx.fillStyle = '#f5f5f5';
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        
        // Mostrar mensaje de instrucción
        ctx.fillStyle = '#999';
        ctx.font = '14px sans-serif';
        ctx.textAlign = 'center';
        ctx.fillText('Ejecuta una simulación para ver el péndulo', canvas.width / 2, canvas.height / 2);
        ctx.textAlign = 'left';
    }
    
    // Resetear valores de los parámetros de entrada (inputs)
    document.getElementById('longitud').value = '1';
    document.getElementById('masa').value = '1';
    document.getElementById('gravedad').value = '9.81';
    document.getElementById('angulo_inicial').value = '30';
    document.getElementById('duracion').value = '10';
    document.getElementById('amortiguamiento').value = '0.1';
    document.querySelector('input[name="tipo"][value="simple"]').checked = true;
    document.getElementById('grupo-amortiguamiento').style.display = 'none';
    
    // Limpiar todos los gráficos de Plotly
    Plotly.purge('graph-angulo');
    Plotly.purge('graph-energia');
    Plotly.purge('graph-velocidad');
    Plotly.purge('graph-fase');
    
    // Resetear valores mostrados
    document.getElementById('info-angulo').textContent = '0.00';
    document.getElementById('info-velocidad').textContent = '0.00';
    document.getElementById('info-energia').textContent = '0.00';
    
    // Mostrar mensaje de estado
    showStatus('Simulación reiniciada', 'info');
    // Limpiar mensaje después de 2 segundos
    setTimeout(() => {
        const status = document.getElementById('status');
        status.textContent = '';
        status.className = 'status';
    }, 2000);
}
