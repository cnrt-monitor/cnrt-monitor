
import os
import requests
from datetime import datetime, timezone

URL = "https://reservapasajes.cnrt.gob.ar/web/ingresar"

TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

API = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

def avisar(mensaje):
    requests.post(
        API,
        data={"chat_id": CHAT_ID, "text": mensaje},
        timeout=15
    )

def comprobar():
    try:
        respuesta = requests.get(
            URL,
            timeout=20,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        disponible = (
            respuesta.status_code == 200
            and len(respuesta.text) > 500
        )

        return disponible, respuesta.status_code

    except requests.RequestException:
        return False, "ERROR DE CONEXION"

def main():
    disponible, estado = comprobar()

    anterior = None

    if os.path.exists("estado.txt"):
        with open("estado.txt", "r") as archivo:
            anterior = archivo.read().strip()

    actual = "disponible" if disponible else "caida"

    if actual != anterior:
        if disponible:
            avisar(
                "🟢 ¡ATENCION! La página de reservas CNRT "
                "volvió a responder. Entrá ahora:\n" + URL
            )
        else:
            avisar(
                "🔴 La página de reservas CNRT no está "
                "respondiendo correctamente."
            )

        with open("estado.txt", "w") as archivo:
            archivo.write(actual)

    print(datetime.now(timezone.utc), estado, actual)

if __name__ == "__main__":
    main()
