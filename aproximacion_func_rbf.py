import numpy as np

def nucleo_rbf(valor_x, centro, desviacion):
    """Calcula la activacion de una funcion de base radial gaussiana."""
    dist = np.abs(valor_x - centro)
    exponente = -(dist**2) / (2 * (desviacion**2))
    return np.exp(exponente)

def predecir_rbf(entrada_x, lista_centros, lista_pesos, sigma_val):
    """Realiza la inferencia en la red RBF."""
    # Calculo capa oculta
    activaciones = np.array([nucleo_rbf(entrada_x, c, sigma_val) for c in lista_centros])
    
    # Salida lineal ponderada
    prediccion = np.dot(lista_pesos, activaciones)
    
    return prediccion, activaciones

# Parametros de la red entrenada
UBICACION_CENTROS = np.array([0.0, 1.5, 3.0, 4.5, 6.0])
SIGMA_GLOBAL = 1.5 
PESOS_SALIDA = np.array([0.15, 0.95, 0.05, -0.85, -0.30])

# Punto de evaluacion
X_TEST = 2.0
valor_predicho, vector_phi = predecir_rbf(X_TEST, UBICACION_CENTROS, PESOS_SALIDA, SIGMA_GLOBAL)

# Comparativa de resultados
valor_objetivo = np.sin(X_TEST)
error_absoluto = abs(valor_objetivo - valor_predicho)

print("-" * 40)
print(f"Entrada (X): {X_TEST}")
print(f"Salida RBF: {valor_predicho:.4f}")
print(f"Seno Real:  {valor_objetivo:.4f}")
print(f"Diferencia: {error_absoluto:.4f}")
print("-" * 40)
