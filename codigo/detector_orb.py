import cv2
import os

# Cargar la imagen de referencia del billete en escala de grises
ruta_ref = os.path.join(os.path.dirname(__file__), "referencia_200.jpg")
imagen_ref = cv2.imread(ruta_ref, 0)
if imagen_ref is None:
    raise FileNotFoundError(f"No se encontró la imagen de referencia: {ruta_ref}")

# Inicializar el detector ORB con un máximo de 3000 características
orb = cv2.ORB_create(3000)

# Encontrar los puntos clave y descriptores en la imagen de referencia
kp1, des1 = orb.detectAndCompute(imagen_ref, None)

# Inicializar el objeto Brute-Force Matcher usando la norma Hamming
bf = cv2.BFMatcher(cv2.NORM_HAMMING)

def verificar_billete(frame):
    # Convertir el fotograma actual a escala de grises
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Encontrar los puntos clave y descriptores en el fotograma de la cámara
    kp2, des2 = orb.detectAndCompute(gray, None)
    
    # Si no se encuentran descriptores, retornar Falso
    if des2 is None:
        return False
    
    # Realizar la búsqueda de los 2 vecinos más cercanos (knnMatch)
    matches = bf.knnMatch(des1, des2, k=2)
    
    buenos = []
    
    # Aplicar el test de razón de Lowe para filtrar coincidencias buenas
    for m, n in matches:
        if m.distance < 0.75 * n.distance:
            buenos.append(m)
            
    # Retornar True si el número de coincidencias supera el umbral de confianza
    return len(buenos) > 40
