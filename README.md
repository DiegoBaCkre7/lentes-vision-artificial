# 👓 Lentes Inteligentes de Asistencia Visual (Detección de Billetes)

Prototipo funcional de asistencia diseñado para personas con discapacidad visual, capaz de identificar billetes mexicanos de **$200 MXN** en tiempo real mediante visión artificial y emitir una alerta auditiva por voz.

![Vista general del prototipo](images/foto-lentes-armados.jpg)
*(Nota: Reemplaza esta ruta con el nombre real de tu foto principal)*

---

### 🎯 Problema y Solución
Las personas con debilidad visual enfrentan dificultades cotidianas para identificar la denominación del papel moneda de forma autónoma y segura. Este proyecto integra una cámara embebida en una montura ergonómica impresa en 3D que procesa el entorno en tiempo real y confirma verbalmente la denominación detectada.

---

### ⚙️ Arquitectura del Sistema

El proyecto se divide en tres etapas principales de ingeniería:

1. **Diseño Mecánico y Manufactura (CAD / 3D Printing):**
   * Montura modelada desde cero en **SolidWorks**, optimizada para alojar el módulo de cámara y distribuir el peso cómodamente.
   * Fabricada mediante impresión 3D FDM utilizando filamento **PLA** (seleccionado como alternativa accesible y ligera frente a resinas SLA).
2. **Procesamiento de Visión Artificial (Python + OpenCV):**
   * Captura de video en tiempo real y preprocesamiento de imagen (escala de grises y reducción de ruido).
   * Detección inicial de regiones de interés mediante **Haar Cascades**.
   * Extracción y comparación de puntos clave (*feature matching*) utilizando el algoritmo **ORB (Oriented FAST and Rotated BRIEF)** para validar patrones únicos del billete de $200 MXN y evitar falsos positivos.
3. **Retroalimentación Auditiva (Text-to-Speech):**
   * Al superar el umbral de coincidencia, el sistema dispara una salida de audio indicando la denominación al usuario sin requerir pantallas.

---

### 🛠️ Tecnologías Utilizadas

* **Software y Visión:** Python 3, OpenCV (`cv2`), NumPy, librería de síntesis de voz (`pyttsx3` / `gTTS`).
* **Algoritmos:** Haar Feature-based Cascade Classifiers, ORB Keypoint Detector & Descriptor.
* **Diseño y Fabricación:** SolidWorks, Impresión 3D (PLA).

---

### 📸 Evidencia y Resultados

| Modelado CAD en SolidWorks | Prototipo Físico (PLA) | Detección en Tiempo Real (OpenCV) |
| :---: | :---: | :---: |
| ![Render CAD](images/render-solidworks.png) | ![Prototipo PLA](images/prototipo-fisico.jpg) | ![Detección OpenCV](images/captura-deteccion.png) |

---

### 🚀 Cómo ejecutar el código

1. Clona este repositorio:
   ```bash
   git clone [https://github.com/TU-USUARIO/assistive-smart-glasses-opencv.git](https://github.com/TU-USUARIO/assistive-smart-glasses-opencv.git)
