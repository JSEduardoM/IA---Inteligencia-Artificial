# Actividades de Inteligencia Artificial - Semestre IX

Este repositorio contiene una colección de scripts en Python que implementan diversos algoritmos y técnicas de Inteligencia Artificial para la resolución de problemas específicos.

## Contenido del Proyecto

A continuación se describen los scripts incluidos y su funcionalidad:

### 1. Reconstrucción de Trayectorias (`reconstruccion_trayectorias.py`)
Utiliza procesamiento de imágenes con OpenCV para detectar líneas de color rojo que han sido cortadas o interrumpidas. Implementa un algoritmo de **Interpolación de Lagrange** para reconstruir la trayectoria faltante basándose en puntos de control vecinos.
- **Entrada:** `trayectoria_cortada.png`
- **Técnicas:** Espacio de color HSV, Morfología matemática, Polinomios de Lagrange.

### 2. Clasificación de Dígitos por CNN (`reconocimiento_digitos_cnn.py`)
Implementa una **Red Neuronal Convolucional (CNN)** desde cero (usando NumPy) para la clasificación de dígitos escritos a mano. El script incluye capas de convolución, pooling (máximo), capas densas y funciones de activación ReLU y Softmax.
- **Entrada:** `digito_siete.png`
- **Técnicas:** Convolución 2D, Propagación hacia adelante manual.

### 3. Sistemas de Lógica Difusa (`calculo_propina_difuso.py`)
Un motor de inferencia difuso diseñado para calcular el porcentaje de propina apropiado en un restaurante basado en dos variables de entrada: la calidad del servicio y la calidad de la comida.
- **Técnicas:** Funciones de membresía triangulares/trapezoidales, Defuzzificación por promedio ponderado.

### 4. Algoritmos Genéticos (AG)
Se incluyen dos variantes de algoritmos evolutivos:
- **Maximización (`algoritmo_genetico_maximizacion.py`):** Busca encontrar el valor máximo de la función $f(x) = x^2$ en el rango [0, 31]. Utiliza selección por ruleta y cruce de un punto.
- **Minimización (`algoritmo_genetico_minimizacion.py`):** Busca el valor mínimo de $f(x) = (x - 5)^2$. Utiliza selección por torneo, cruce de dos puntos y mutación de bits.

### 5. Redes de Base Radial (`aproximacion_func_rbf.py`)
Implementa una red **RBF (Radial Basis Function)** para aproximar la función trigonométrica $f(x) = \sin(x)$. Utiliza núcleos gaussianos para transformar la entrada y una capa de pesos lineales para la salida decorrelacionada.

## Requisitos

Para ejecutar estos scripts, asegúrese de tener instaladas las siguientes bibliotecas:

```bash
pip install numpy pillow opencv-python
```

## Instrucciones de Uso

Cada script es independiente y se puede ejecutar directamente:

```bash
# 1. Reconstrucción de Imágenes
python reconstruccion_trayectorias.py

# 2. Red Neuronal Convolucional (CNN)
python reconocimiento_digitos_cnn.py

# 3. Lógica Difusa (Propina)
python calculo_propina_difuso.py

# 4. Algoritmos Genéticos
python algoritmo_genetico_maximizacion.py
python algoritmo_genetico_minimizacion.py

# 5. Redes de Base Radial (RBF)
python aproximacion_func_rbf.py
```

*Nota: Asegúrese de que los archivos de recursos (`trayectoria_cortada.png`, `digito_siete.png`) se encuentren en el mismo directorio que los scripts.*
