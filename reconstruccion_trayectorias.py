import cv2
import numpy as np
from scipy.spatial import distance

def extraer_mascara_color(src_img):
    """Detecta pixeles VERDES en el espacio de color HSV de forma robusta."""
    img_hsv = cv2.cvtColor(src_img, cv2.COLOR_BGR2HSV)
    # Rango para verde
    rango_verde = cv2.inRange(img_hsv, (35, 40, 40), (85, 255, 255))
    kernel = np.ones((3,3), np.uint8)
    refinada = cv2.morphologyEx(rango_verde, cv2.MORPH_CLOSE, kernel)
    return refinada

def restaurar_puntos_faltantes(capa_mascara, img_original):
    """Une segmentos separados de la trayectoria usando analisis de componentes conectados."""
    AMARILLO_RECONSTRUCCION = (0, 255, 255)
    copia_trabajo = img_original.copy()
    
    # Encontrar componentes conectados (segmentos de la trayectoria)
    num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(capa_mascara, connectivity=8)
    
    # Filtrar el fondo (label 0) y componentes muy pequeños
    componentes = []
    for i in range(1, num_labels):
        if stats[i, cv2.CC_STAT_AREA] > 50:
            componentes.append(np.column_stack(np.where(labels == i)))
            
    if len(componentes) < 2:
        print("No se encontraron múltiples segmentos separados para unir.")
        return copia_trabajo

    print(f"Detectados {len(componentes)} segmentos de trayectoria.")

    # Calcular grosor para los trazos
    dist_transform = cv2.distanceTransform(capa_mascara, cv2.DIST_L2, 5)
    max_val = np.max(dist_transform)
    grosor_dibujo = max(1, int(max_val * 2 * 0.8)) 
    radio_circulo = int(grosor_dibujo / 2)

    # Conectar cada componente
    unidos = set()
    for i in range(len(componentes)):
        min_dist = float('inf')
        closest_pair = None
        target_comp = -1
        
        for j in range(len(componentes)):
            if i == j: continue
            
            pts_i = componentes[i][::10]
            pts_j = componentes[j][::10]
            
            dists = distance.cdist(pts_i, pts_j, 'euclidean')
            min_d = np.min(dists)
            
            if min_d < min_dist:
                min_dist = min_d
                idx_i, idx_j = np.unravel_index(np.argmin(dists), dists.shape)
                closest_pair = (pts_i[idx_i], pts_j[idx_j])
                target_comp = j
        
        if min_dist < 300:
            p1 = (closest_pair[0][1], closest_pair[0][0])
            p2 = (closest_pair[1][1], closest_pair[1][0])
            
            # Dibujar union con el grosor de la linea adelgazada
            cv2.line(copia_trabajo, p1, p2, AMARILLO_RECONSTRUCCION, grosor_dibujo)
            cv2.circle(copia_trabajo, p1, radio_circulo, AMARILLO_RECONSTRUCCION, -1)
            cv2.circle(copia_trabajo, p2, radio_circulo, AMARILLO_RECONSTRUCCION, -1)
            print(f"Uniendo segmento {i} con {target_comp}")

    return copia_trabajo

try:
    fuente = cv2.imread("trayectoria_cortada.png")
    if fuente is None:
        print("Error: No se encontro trayectoria_cortada.png")
    else:
        mascara = extraer_mascara_color(fuente)
        resultado = restaurar_puntos_faltantes(mascara, fuente)
        cv2.imwrite("resultado_reconstruccion.png", resultado)
        print("="*60)
        print("Proceso finalizado. El resultado en 'resultado_reconstruccion.png' muestra las uniones en AMARILLO.")
except Exception as e:
    print(f"Error: {e}")
