
import os
import requests

URL = "https://reservapasajes.cnrt.gob.ar/web/ingresar"

TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

API = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

def avisar(mensaje):
    requests.post(
        API,
        data={"chat_id": CHAT_ID, "text": mensaje},
        timeout=15
    ).raise_for_status()

def comprobar():
    try:
        r = requests.get(
            URL,
            timeout=25,
            allow_redirects=True,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        return r.status_code == 200 and len(r.content) > 500
    except requests.RequestException:
        return False

def main():
    disponible = comprobar()

    anterior = os.environ.get("GITHUB_PREVIOUS_STATE", "")

    if disponible and anterior != "disponible":
        avisar(
            "🟢 ¡CNRT VOLVIO A RESPONDER!\n\n"
            "Ingresá ahora para intentar sacar tu pasaje:\n"
            + URL
        )

    elif not disponible and anterior == "disponible":
        avisar("🔴 CNRT dejó de responder.")

    print("Estado CNRT:", "DISPONIBLE" if disponible else "NO DISPONIBLE")

if __name__ == "__main__":
    main()
