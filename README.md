# 👓 Lentes Inteligentes de Asistencia Visual (Detección de Billetes)

Prototipo funcional de asistencia diseñado para personas con discapacidad visual, capaz de identificar billetes mexicanos de **$200 MXN** en tiempo real mediante visión artificial y emitir una alerta auditiva por voz.

![Vista general del prototipo](Imagenes/foto-lentes-armados.jpg)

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

| Modelado CAD en SolidWorks | Prototipo Físico (PLA) |
| :---: | :---: | 
| ![Render CAD](Imagenes/render-solidworks.jpg) | ![Prototipo PLA](Imagenes/prototipo-fisico.jpg) | 

---

### 📊 Resultados

- **Primer enfoque (solo Haar Cascade):** requería miles de imágenes positivas y negativas para entrenarse y generaba falsos positivos, detectando objetos del entorno como si fueran billetes.
- **Enfoque final (Haar Cascade + ORB):** Haar Cascade detecta la forma rectangular del billete y, si pasa ese filtro, ORB compara la imagen contra una imagen de referencia. Con **40 coincidencias** o más se confirma que es un billete de $200 MXN.
- **Efectividad en pruebas:** de 10 detecciones, solo 2 o 3 fallaban (aproximadamente 70-80% de acierto).

---

### 🔧 Hardware utilizado

- **Cámara:** Logitech C920 HD Pro (webcam USB)
- **Procesamiento:** MacBook Pro de 16 pulgadas (2019)
- **Salida de audio:** bocina integrada de la laptop
- **Alimentación:** conexión USB a la computadora

---

### 👥 Equipo y mi aportación

Proyecto final de 8.º semestre de Ingeniería Mecatrónica (ITSPR), desarrollado en equipo de 5 personas:

- **Programación en Python y diseño CAD (2 integrantes):** desarrollo del sistema de visión artificial y modelado de la montura. **Yo participé en ambas partes.** El diseño comenzó en Fusion 360 y se concluyó en SolidWorks por requerimiento del profesor.
- **Ensamblado del prototipo (1 integrante).**
- **Documentación e investigación (2 integrantes).**
- **Todo el equipo** participó en las pruebas y en la recolección de imágenes de referencia para el Haar Cascade.

---

### 🚀 Cómo ejecutar el código

1. Clona este repositorio:
   ```bash
   git clone [https://github.com/TU-USUARIO/assistive-smart-glasses-opencv.git](https://github.com/TU-USUARIO/assistive-smart-glasses-opencv.git)
