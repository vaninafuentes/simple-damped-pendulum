# 🔬 Péndulo TFI — Simulación Computacional

## Descripción
Simulación interactiva del péndulo simple y amortiguado desarrollada 
como Trabajo Final Integrador de Física — Ingeniería en Informática, 
Universidad de Mendoza sede San Rafael.

## Autor
Fuentes Vanina y Luna Romero

## Tecnologías utilizadas
numpy, matplotlib, scipy, sympy, Python 3

## Estructura del proyecto
```
main.py
README.md
requirements.txt
assets/
config/
numerics/
physics/
simulation/
visualization/
```

## Cómo ejecutar
1. Instalar las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
2. Ejecutar el archivo principal:
   ```bash
   python main.py
   ```

## Física aplicada
- Péndulo simple: ecuación diferencial d²θ/dt² = -(g/L)*sin(θ)
- Péndulo amortiguado: d²θ/dt² = -(g/L)*sin(θ) - b*dθ/dt
- Solución analítica para ángulos pequeños: θ(t) = θ₀·cos(√(g/L)·t)
- Energía cinética, potencial y mecánica total

## Método numérico
Runge-Kutta de 4to orden (RK4) implementado manualmente

## Características de la simulación
- Animación en tiempo real del péndulo
- Comparación visual entre solución numérica y analítica
- Gráfico de energía mecánica en el tiempo
- Controles interactivos: sliders de longitud, ángulo, 
  gravedad y amortiguamiento
- Botones de inicio y pausa

## Licencia
Proyecto académico — Universidad de Mendoza 2026