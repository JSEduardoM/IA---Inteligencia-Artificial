import numpy as np
from PIL import Image

# Semilla fija para consistencia en resultados
np.random.seed(3)

class FuncionesActivacion:
    @staticmethod
    def relu_func(datos):
        """Rectified Linear Unit."""
        return np.maximum(0, datos)

    @staticmethod
    def softmax_func(datos):
        """Calcula probabilidades para clasificacion multiclase."""
        exp_vals = np.exp(datos - np.max(datos, axis=-1, keepdims=True))
        return exp_vals / np.sum(exp_vals, axis=-1, keepdims=True)

# ... [clases intermedias sin cambios grandes] ...

def preparar_imagen(ubicacion):
    """Carga, binariza y normaliza una imagen para la red."""
    img_gray = Image.open(ubicacion).convert('L')
    img_resized = img_gray.resize((28, 28))
    
    # Binarizacion simple para resaltar el digito
    img_bin = img_resized.point(lambda x: 255 if x > 128 else 0, 'L')
    
    arreglo = np.array(img_bin)
    
    # Normalizacion tipica [-1, 1]
    normalizada = (arreglo - 127.5) / 127.5
    return normalizada.reshape(1, 1, 28, 28)

class CapaConvolucional:
    def __init__(self, canales_in, canales_out, tam_kernel, paso=1, relleno=1):
        self.canales_in = canales_in
        self.canales_out = canales_out
        self.tam_kernel = tam_kernel
        self.paso = paso
        self.relleno = relleno
        
        # Inicializacion de He
        factor = np.sqrt(2. / (tam_kernel * tam_kernel * canales_in))
        self.filtros = np.random.randn(canales_out, canales_in, tam_kernel, tam_kernel) * factor
        
        # MEJORA: Si es la primera capa, inicializamos algunos filtros como detectores de bordes
        if canales_in == 1 and canales_out >= 2:
            # Filtro vertical (Sobel)
            sobel_v = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
            self.filtros[0, 0] = sobel_v
            # Filtro horizontal (Sobel)
            sobel_h = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]])
            self.filtros[1, 0] = sobel_h
            
        self.sesgo = np.zeros(canales_out)

    def propagacion_adelante(self, entrada):
        n_batch, _, alto_in, ancho_in = entrada.shape
        alto_out = (alto_in + 2 * self.relleno - self.tam_kernel) // self.paso + 1
        ancho_out = (ancho_in + 2 * self.relleno - self.tam_kernel) // self.paso + 1
        
        # Aplicacion de padding
        padding_cfg = ((0,0), (0,0), (self.relleno, self.relleno), (self.relleno, self.relleno))
        entrada_pad = np.pad(entrada, padding_cfg, mode='constant')
        mapas_salida = np.zeros((n_batch, self.canales_out, alto_out, ancho_out))

        # Convolucion manual
        for b in range(n_batch):
            for f in range(self.canales_out):
                for i in range(alto_out):
                    for j in range(ancho_out):
                        y_start = i * self.paso
                        x_start = j * self.paso
                        region = entrada_pad[b, :, y_start : y_start + self.tam_kernel, x_start : x_start + self.tam_kernel]
                        mapas_salida[b, f, i, j] = np.sum(region * self.filtros[f]) + self.sesgo[f]
        return mapas_salida

class CapaPooling:
    def __init__(self, tam_pool=2, paso=2):
        self.tam_pool = tam_pool
        self.paso = paso

    def propagacion_adelante(self, entrada):
        n_batch, canales, alto_in, ancho_in = entrada.shape
        alto_out = (alto_in - self.tam_pool) // self.paso + 1
        ancho_out = (ancho_in - self.tam_pool) // self.paso + 1
        salida = np.zeros((n_batch, canales, alto_out, ancho_out))

        for b in range(n_batch):
            for c in range(canales):
                for i in range(alto_out):
                    for j in range(ancho_out):
                        y_start, x_start = i * self.paso, j * self.paso
                        ventana = entrada[b, c, y_start : y_start + self.tam_pool, x_start : x_start + self.tam_pool]
                        salida[b, c, i, j] = np.max(ventana) 
        return salida

class CapaDensa:
    def __init__(self, dims_in, dims_out):
        self.pesos = np.random.randn(dims_out, dims_in) * np.sqrt(2. / dims_in)
        self.sesgo = np.zeros(dims_out)

    def propagacion_adelante(self, entrada):
        return np.dot(entrada, self.pesos.T) + self.sesgo

class RedNeuronalCNN:
    def __init__(self):
        # Arquitectura inspirada en LeNet adaptada
        self.c1 = CapaConvolucional(canales_in=1, canales_out=32, tam_kernel=3)
        self.p1 = CapaPooling()
        self.c2 = CapaConvolucional(canales_in=32, canales_out=64, tam_kernel=3)
        self.p2 = CapaPooling()
        
        # Dimensiones resultantes tras pooling: 28->14->7
        self.d1 = CapaDensa(dims_in=7*7*64, dims_out=128)
        self.d2 = CapaDensa(dims_in=128, dims_out=10)

    def procesar(self, datos_entrada):
        x = self.c1.propagacion_adelante(datos_entrada)
        x = FuncionesActivacion.relu_func(x) 
        x = self.p1.propagacion_adelante(x)
        
        x = self.c2.propagacion_adelante(x)
        x = FuncionesActivacion.relu_func(x)
        x = self.p2.propagacion_adelante(x)
        
        batch_size = x.shape[0]
        x_plano = x.reshape(batch_size, -1)
        
        x = self.d1.propagacion_adelante(x_plano)
        x = FuncionesActivacion.relu_func(x) 
        
        prediccion_final = self.d2.propagacion_adelante(x)
        return FuncionesActivacion.softmax_func(prediccion_final)

def preparar_imagen(ubicacion):
    """Carga, binariza y normaliza una imagen para la red."""
    img_gray = Image.open(ubicacion).convert('L')
    img_resized = img_gray.resize((28, 28))
    
    # Binarizacion simple
    img_bin = img_resized.point(lambda x: 255 if x > 128 else 0, 'L')
    arreglo = np.array(img_bin)
    
    # MEJORA: Detectar si el fondo es claro e invertir 
    # (MNIST espera digito blanco sobre fondo negro)
    if np.mean(arreglo) > 127:
        arreglo = 255 - arreglo
        
    # Normalizacion tipica [-1, 1]
    normalizada = (arreglo - 127.5) / 127.5
    return normalizada.reshape(1, 1, 28, 28)

# Ejecucion de prueba
try:
    tensor_img = preparar_imagen('digito_siete.png')
    modelo = RedNeuronalCNN()
    probabilidades = modelo.procesar(tensor_img)
    digito = np.argmax(probabilidades)

    print("\n" + "*"*40)
    print(f"ANALISIS DE IMAGEN CON CNN")
    print(f"Digito Identiicado: {digito}")
    print(f"Indice de Certeza: {probabilidades[0][digito]:.4f}")
    print("*"*40)
except Exception as e:
    print(f"Error al procesar imagen: {e}")

print("\nValidacion de Operacion Matematica de la Actividad:")
sub_region = np.array([[7, 2, 3], [4, 5, 3], [3, 3, 2]])
filtro_test = np.array([[1, 0, -1], [1, 0, -1], [1, 0, -1]])
calculo_op = np.sum(sub_region * filtro_test)
print(f"Resultado Teorico: 6")
print(f"Resultado Obtenido: {calculo_op}")
