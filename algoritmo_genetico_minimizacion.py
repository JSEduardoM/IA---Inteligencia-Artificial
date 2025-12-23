import random 

def evaluar_fitness(valor_x):
    """Calcula la distancia al cuadrado respecto al objetivo (x-5)^2."""
    return (valor_x - 5)**2

def inicializar_poblacion(valor_min, valor_max, cantidad): 
    """Crea una poblacion aleatoria dentro de un rango especifico."""
    return [random.randint(valor_min, valor_max) for _ in range(cantidad)]

def codificar_binario(valor_decimal, cantidad_bits):
    """Convierte un decimal a una representacion binaria en lista."""
    bits_lista = [0] * cantidad_bits
    indice = 0
    temp = valor_decimal
    while temp > 0:
        bits_lista[indice] = temp % 2
        temp //= 2
        indice += 1
    return bits_lista[::-1]

def decodificar_binario(lista_bits):
    """Convierte una cadena de bits en formato lista a decimal."""
    resultado = 0
    exponente = len(lista_bits) - 1
    for bit in lista_bits:
        resultado += (bit * (2 ** exponente))
        exponente -= 1
    return resultado 

def seleccion_torneo(candidatos):
    """Realiza una seleccion competitiva entre pares de la poblacion."""
    ganadores = []
    num_competencias = len(candidatos)
    
    while num_competencias > 0:
        rival1 = random.choice(candidatos)
        rival2 = random.choice(candidatos)
    
        # Evitar comparar el mismo individuo si es posible
        if len(set(candidatos)) > 1:
            while rival1 == rival2:
                rival2 = random.choice(candidatos)

        # En minimizacion, el menor fitness es el mejor
        if evaluar_fitness(rival1) < evaluar_fitness(rival2):
            ganadores.append(rival1)
        else:
            ganadores.append(rival2)

        num_competencias -= 1
    return ganadores

def cruce_dos_puntos(longitud, p1, p2):
    """Intercambia segmentos entre dos padres usando dos puntos de corte."""
    corte1 = random.randint(1, longitud - 2)
    corte2 = random.randint(corte1 + 1, longitud - 1)
    
    # Intercambio de la seccion media
    p1[corte1:corte2], p2[corte1:corte2] = p2[corte1:corte2], p1[corte1:corte2]
    return p1, p2
    
VALOR_OBJETIVO = 5
poblacion = inicializar_poblacion(0, 31, 6)
generacion_actual = []
NUM_BITS = 5
contador_gen = 0

# Bucle evolutivo hasta encontrar el valor 5
while VALOR_OBJETIVO not in generacion_actual:
    generacion_actual = seleccion_torneo(poblacion)

    # Imprimir solo cada 5 generaciones o al principio para no saturar
    if contador_gen % 5 == 0:
        print(f"Generacion {contador_gen}: {generacion_actual}")
        
    contador_gen += 1
    
    PROB_CRUCE_GEN = 0.8
    PROB_MUTACION_GEN = 0.1

    for idx in range(0, len(generacion_actual)//2):
        if random.random() < PROB_CRUCE_GEN:
            # Seleccion de pareja para cruce
            padre_a = codificar_binario(generacion_actual[idx], NUM_BITS)
            padre_b = codificar_binario(generacion_actual[idx+1], NUM_BITS)
            
            hijo_a_bin, hijo_b_bin = cruce_dos_puntos(len(padre_a), padre_a, padre_b)
            
            # Aplicacion selectiva de mutacion
            if random.random() < PROB_MUTACION_GEN:
                punto = random.randint(0, NUM_BITS - 1)
                hijo_a_bin[punto] ^= 1
            
            if random.random() < PROB_MUTACION_GEN:
                punto = random.randint(0, NUM_BITS - 1)
                hijo_b_bin[punto] ^= 1
    
            generacion_actual[idx] = decodificar_binario(hijo_a_bin)
            generacion_actual[idx+1] = decodificar_binario(hijo_b_bin)

    poblacion = generacion_actual[:]
    
print(f"Objetivo alcanzado en generacion {contador_gen}: {generacion_actual}")
