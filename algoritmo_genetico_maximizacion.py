import random 

def funcion_objetivo(valor):
    """Calcula el cuadrado del valor dado."""
    return valor**2

def crear_poblacion_inicial(tamano_pob): 
    """Genera una lista de individuos aleatorios entre 0 y 31."""
    return [random.randint(0, 31) for _ in range(tamano_pob)]

def convertir_decimal_a_binario(numero, num_bits=5):
    """Transforma un numero decimal a una lista de bits."""
    return [int(bit) for bit in bin(numero)[2:].zfill(num_bits)]

def convertir_binario_a_decimal(lista_bits):
    """Transforma una lista de bits a un valor decimal."""
    valor_decimal = 0
    for i, bit in enumerate(reversed(lista_bits)):
        valor_decimal += bit * (2 ** i)
    return valor_decimal 

def seleccion_por_ruleta(individuos):
    """Selecciona individuos basados en su aptitud usando el metodo de la ruleta."""
    aptitud_total = sum(funcion_objetivo(ind) for ind in individuos)
    if aptitud_total == 0: 
        return random.choices(individuos, k=len(individuos))
    
    probabilidades = [funcion_objetivo(ind) / aptitud_total for ind in individuos]
    return random.choices(individuos, weights=probabilidades, k=len(individuos))

def cruce_un_punto(padre1, padre2):
    """Realiza el cruce de un solo punto entre dos cadenas de bits."""
    largo = len(padre1)
    punto_corte = random.randint(1, largo - 1) 
    
    descendiente1 = padre1[:punto_corte] + padre2[punto_corte:]
    descendiente2 = padre2[:punto_corte] + padre1[punto_corte:]
    
    return descendiente1, descendiente2

# Configuracion de parametros
TAMANO_POB = 4           
BITS_CROMOSOMA = 5            
PROB_CRUCE = 0.9         
PROB_MUTACION = 0.05     
MAX_GENERACIONES = 20

poblacion_actual = crear_poblacion_inicial(TAMANO_POB)
print(f"Poblacion inicial: {poblacion_actual}")

for generacion in range(MAX_GENERACIONES):
    # Seleccion de la reserva de apareamiento
    pool_apareamiento = seleccion_por_ruleta(poblacion_actual)
    
    proxima_generacion = []
    
    # Proceso de cruce y mutacion
    for i in range(0, len(pool_apareamiento), 2):
        bin_p1 = convertir_decimal_a_binario(pool_apareamiento[i], BITS_CROMOSOMA)
        bin_p2 = convertir_decimal_a_binario(pool_apareamiento[i+1], BITS_CROMOSOMA)
        
        if random.random() < PROB_CRUCE:
            hijo1_bin, hijo2_bin = cruce_un_punto(bin_p1, bin_p2)
        else:
            hijo1_bin, hijo2_bin = bin_p1[:], bin_p2[:]
            
        # Mutacion de los descendientes
        for genoma in [hijo1_bin, hijo2_bin]:
            for pos in range(BITS_CROMOSOMA):
                if random.random() < PROB_MUTACION:
                    genoma[pos] ^= 1 
            
            proxima_generacion.append(convertir_binario_a_decimal(genoma))

    poblacion_actual = proxima_generacion[:]
    
    # Evaluar si se encontro la solucion optima (31 para x^2 en 5 bits)
    mejor_individuo = max(poblacion_actual, key=funcion_objetivo)
    
    if mejor_individuo == 31:
        print(f"Solucion optima encontrada en generacion {generacion}: {mejor_individuo}")
        break

print(f"Poblacion final: {poblacion_actual}")
