# 👓 Lentes inteligentes de asistencia visual (detección de billetes)

> **English summary:** Assistive smart-glasses prototype for visually impaired people that identifies Mexican $200 MXN banknotes in real time. It combines a multimodal AI classifier (OpenAI API), ORB feature matching and a Haar Cascade, and announces the result by voice. Team project (5 people); I contributed to the Python vision software and the CAD design.

Prototipo de asistencia para personas con discapacidad visual que identifica billetes mexicanos de **$200 MXN** mediante visión artificial y avisa el resultado por voz.

![Vista general del prototipo](Imagenes/foto-lentes-armados.jpg)

---

## 🎯 Problema y solución

Las personas con debilidad visual tienen dificultades para identificar de forma autónoma y segura la denominación del papel moneda. Este proyecto integra una cámara en una montura impresa en 3D. Al presionar un botón en el armazón, el sistema captura la imagen, verifica si es un billete real de $200 y lo anuncia por voz.

---

## ⚙️ Cómo funciona

Al presionar el botón del armazón (que funciona como clic derecho del mouse), el sistema captura un fotograma y lo valida en tres capas:

1. **Clasificación con IA (OpenAI API, `gpt-4.1-mini`):** distingue entre billete de $200, foto de billete, hoja de papel, billete de juguete y otro objeto.
2. **ORB (OpenCV):** compara los puntos clave de la imagen contra una imagen de referencia del billete (3000 características, filtro de razón de Lowe de 0.75). Con **más de 40 coincidencias** se considera válido.
3. **Haar Cascade (`cascade.xml`):** confirma la forma rectangular del billete. Fue entrenado por el equipo con fotografías propias (aprox. 50 imágenes positivas y entre 60-100 negativas) usando Cascade Trainer GUI. El modelo resultante tiene 16 etapas y trabaja con ventanas de 24×24 píxeles.

Tras cada captura, el sistema anuncia por voz el resultado de la clasificación con IA (por ejemplo, *"Imagen de billete falsa"* o *"Billete didáctico"*). Si además pasa las capas 2 y 3, emite un pitido y confirma *"Billete de doscientos detectado"* (síntesis de voz con `pyttsx3`).

---

## 🛠️ Tecnologías

- **Software:** Python 3, OpenCV, pynput, pyttsx3, OpenAI API
- **Algoritmos:** Haar Cascade, ORB (Oriented FAST and Rotated BRIEF), BFMatcher con knnMatch
- **Diseño y fabricación:** SolidWorks (se inició en Fusion 360), impresión 3D FDM en PLA

---

## 🔧 Hardware

- **Cámara:** Logitech C920 HD Pro (USB)
- **Procesamiento:** MacBook Pro 16" (2019) con Windows
- **Audio:** bocina integrada de la laptop
- **Alimentación:** conexión USB a la computadora
- **Control:** botón en el armazón que simula el clic derecho

---

## 📸 Evidencia

| Modelado CAD en SolidWorks | Prototipo físico (PLA) |
| --- | --- |
| ![Render CAD](Imagenes/render-solidworks.jpg) | ![Prototipo PLA](Imagenes/prototipo-fisico.jpg) | 

---

## 📊 Resultados

- **Primer enfoque (solo Haar Cascade):** un cascade robusto normalmente requiere miles de imágenes de entrenamiento y el equipo solo pudo recolectar unas 50 positivas, por lo que generaba falsos positivos, detectando objetos del entorno como si fueran billetes.
- **Enfoque final (clasificador IA + ORB + Haar Cascade):** ORB compara contra una imagen de referencia y las capas se validan en cadena, lo que redujo mucho los falsos positivos.
- **Efectividad en pruebas:** de 10 detecciones, solo 2 o 3 fallaban (aproximadamente 70-80% de acierto).

---

## 👥 Equipo y mi aportación

Proyecto final de 8.º semestre de Ingeniería Mecatrónica (ITSPR), desarrollado por un equipo de 5 personas:

- **Programación en Python y diseño CAD (2 integrantes):** yo participé en ambas partes.
- **Ensamblado del prototipo:** 1 integrante.
- **Documentación e investigación:** 2 integrantes.
- **Todo el equipo** participó en las pruebas y en la recolección de imágenes de referencia.

---

## 📁 Estructura del repositorio

```
├── codigo/
│   ├── main.py             # Programa principal
│   ├── clasificador_ia.py  # Capa 1: clasificación con OpenAI
│   ├── detector_orb.py     # Capa 2: validación con ORB
│   ├── cascade.xml         # Capa 3: Haar Cascade
│   └── referencia_200.jpg  # Imagen de referencia del billete
├── cad/                    # Piezas y ensambles de SolidWorks
├── dataset/
│   └── positivas/          # ~50 imágenes usadas para entrenar el Haar Cascade
├── Imagenes/                 # Imágenes del README
└── requirements.txt
```

---

## 🚀 Instalación y uso

1. Clona el repositorio e instala las dependencias:

```bash
git clone https://github.com/DiegoBaCkre7/lentes-vision-artificial.git
cd lentes-vision-artificial
pip install -r requirements.txt
```

2. Define tu clave de OpenAI como variable de entorno:

```bash
# Windows (PowerShell)
setx OPENAI_API_KEY "tu_clave"

# macOS / Linux
export OPENAI_API_KEY="tu_clave"
```

3. Conecta una webcam y ejecuta:

```bash
python codigo/main.py
```

**Uso:** presiona el **clic derecho del mouse** (o el botón del prototipo) para capturar y analizar. Presiona **`q`** en la ventana de la cámara para salir.

---

## ⚠️ Limitaciones

- Solo reconoce el billete de $200 MXN.
- Requiere internet y una clave de API con saldo para la capa de clasificación.
- Probado en Windows; en otros sistemas el pitido usa la campana de la terminal.
- - En macOS, `pynput` necesita permiso de accesibilidad (Ajustes del Sistema → Privacidad y seguridad → Accesibilidad) para detectar el clic del mouse. En Linux, `pyttsx3` requiere tener instalado `espeak`.
- El rendimiento depende de la iluminación y del ángulo del billete.

---

## 👤 Autor

**Diego Bacre Cagnant**, Ingeniería Mecatrónica, Instituto Tecnológico Superior de Poza Rica.
