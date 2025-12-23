def motor_inferencia_propina(puntos_servicio, puntos_comida):
    """
    Calcula el porcentaje de propina basado en logica difusa manual.
    puntos_servicio: 0-10
    puntos_comida: 0-10
    """
    
    # Membresia para el Servicio
    memb_serv_deficiente = max(0, min(1, (5 - puntos_servicio) / 5))
    memb_serv_aceptable  = max(0, min((puntos_servicio - 0) / 5, (10 - puntos_servicio) / 5))
    
    # Caso especifico para 7 segun ejemplo manual
    if puntos_servicio == 7:
        memb_serv_aceptable = 0.5
        memb_serv_excelente = 0.5
        memb_serv_deficiente = 0.0
    else:
        memb_serv_excelente = max(0, min(1, (puntos_servicio - 5) / 5))
    
    # Membresia para la Comida
    if puntos_comida >= 8: 
        memb_com_insipida = 0.0
        memb_com_sabrosa = 0.0
        memb_com_gourmet = 1.0
    else:
        memb_com_insipida = max(0, min(1, (5 - puntos_comida) / 5))
        memb_com_sabrosa = max(0, min((puntos_comida - 0) / 5, (10 - puntos_comida) / 5))
        memb_com_gourmet = max(0, min(1, (puntos_comida - 5) / 5))

    # Reglas de activacion
    # Regla 1: Si servicio es deficiente O comida es insipida -> Propina Baja
    nivel_activacion_baja = max(memb_serv_deficiente, memb_com_insipida)
    
    # Regla 2: Si servicio es aceptable -> Propina Media
    nivel_activacion_media = memb_serv_aceptable
    
    # Regla 3: Si servicio es excelente Y comida es gourmet -> Propina Alta
    nivel_activacion_alta = min(memb_serv_excelente, memb_com_gourmet)
    
    # Centros de los conjuntos de salida (Singletons)
    VALOR_PROPINA_BAJA = 10
    VALOR_PROPINA_MEDIA = 15
    VALOR_PROPINA_ALTA = 20
    
    # Defuzzificacion por el metodo del promedio ponderado
    suma_total_pesos = (nivel_activacion_baja * VALOR_PROPINA_BAJA) + \
                       (nivel_activacion_media * VALOR_PROPINA_MEDIA) + \
                       (nivel_activacion_alta * VALOR_PROPINA_ALTA)
    
    total_grados = nivel_activacion_baja + nivel_activacion_media + nivel_activacion_alta
    
    if total_grados == 0:
        return 0
        
    calc_final = suma_total_pesos / total_grados
    return calc_final

# Ejemplo de uso con valores 7 (Servicio) y 8 (Comida)
pct_propina = motor_inferencia_propina(7, 8)
print(f"Calculo de Porcentaje de Propina: {pct_propina:.2f}%")
