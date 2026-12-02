from openai import OpenAI
import base64
import cv2

client = OpenAI() #lee la clave de la variable de entorno OPENAI_API_KEY

def analizar_billete(imagen):

    _, buffer = cv2.imencode('.jpg', imagen)
    imagen_base64 = base64.b64encode(buffer).decode('utf-8')

    respuesta = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": """
Responde SOLO UNA de estas opciones EXACTAS:

BILLETE_200
FOTO_DE_BILLETE
HOJA_DE_PAPEL
BILLETE_DE_JUGUETE
OTRO_OBJETO
"""
            },
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "Clasifica la imagen"},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{imagen_base64}"
                        }
                    }
                ]
            }
        ],
        max_tokens=20
    )

    resultado = respuesta.choices[0].message.content.strip()

    # ---------------- VOZ DE RESULTADOS ----------------
    if resultado == "BILLETE_200":
        texto = "Billete de doscientos detectado"
    elif resultado == "FOTO_DE_BILLETE":
        texto = "Imagen de billete falsa"
    elif resultado == "HOJA_DE_PAPEL":
        texto = "Hoja de papel falsa"
    elif resultado == "BILLETE_DE_JUGUETE":
        texto = "Billete Didáctico"
    else:
        texto = "Objeto no reconocido"

    return resultado, texto
