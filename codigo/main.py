import cv2
import time
import threading
from pynput import mouse
import os
import pyttsx3
import platform

if platform.system() == "Windows":
    import winsound
    def pitido():
        winsound.Beep(1500, 400)
else:
    def pitido():
        print("\a", end="", flush=True)

from obr_entrenado import analizar_billete  
from detector_orb import verificar_billete  

# VOZ
def hablar(texto):
    engine = pyttsx3.init()
    engine.say(texto)
    engine.runAndWait()

# CASCADE
ruta = os.path.join(os.path.dirname(__file__), "cascade.xml")
cascade = cv2.CascadeClassifier(ruta)

# CAMARA
cap = cv2.VideoCapture(0)

ultimo = 0
cooldown = 3

def proceso():

    global ultimo

    ret, frame = cap.read()
    if not ret:
        return

    print("\n--- NUEVA CAPTURA ---")

    # 1. IDENTIFICACION
    resultado, voz = analizar_billete(frame)
    print("RESULTADO:", resultado)
    threading.Thread(
        target=hablar,
        args=(voz,),
        daemon=True
    ).start()

    # 2. ORB
    if not verificar_billete(frame):
        print("ORB fallo")
        return

    # 3. CASCADE
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    detect = cascade.detectMultiScale(gray, 1.1, 8)

    if len(detect) == 0:
        print("CASCADE fallo")
        return

    # OK FINAL
    if time.time() - ultimo > cooldown:

        print("BILLETE CONFIRMADO")

        winsound.Beep(1500, 400)

        threading.Thread(
            target=hablar,
            args=("Billete de doscientos detectado",),
            daemon=True
        ).start()

        ultimo = time.time()

# CLICK GLOBAL
def on_click(x, y, button, pressed):

    if pressed and str(button) == "Button.right":
        threading.Thread(target=proceso, daemon=True).start()

listener = mouse.Listener(on_click=on_click)
listener.start()

# PREVIEW
while True:

    ret, frame = cap.read()

    if ret:
        cv2.imshow("Camara", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
