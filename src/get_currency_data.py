# Autor: Sara Reina
# GitHub: 

import requests # Para hacer solicitudes HTTP
from bs4 import BeautifulSoup # Para analizar y extraer información del HTML

def get_currency_data():
    url = "http://localhost/currencyflow/web/index.html"

    try:
        # Intentar hacer la solicitud
        response = requests.get(url, timeout=5) # Si el servidor no responde en 5 segundos, lanza un error Timeout
        response.raise_for_status()  # Lanza HTTPerror si el código HTTP no es 200
    except requests.exceptions.ConnectionError:
        print("❌ Error: no se pudo conectar con el servidor local.")
        return
    except requests.exceptions.Timeout:
        print("⚠️ Error: la solicitud tardó demasiado en responder.")
        return
    except requests.exceptions.HTTPError as e:
        print(f"❌ Error HTTP: {e}")
        return
    except requests.exceptions.RequestException as e: # Captura cualquier otro error relacionado con la solicitud (red, url mal, error interno...)
        print(f"⚠️ Error inesperado al hacer la solicitud: {e}")
        return

    # Si todo va bien, parseamos el HTML
    soup = BeautifulSoup(response.text, "html.parser")

    ids = [
        "rate-eur-usd",
        "rate-eur-gbp",
        "rate-usd-jpy"
    ]

    print("\n=== Tipos de cambio obtenidos ===")
    # Recorremos la lista de IDs y buscamos cada uno en el HTML
    for i in ids:
        el = soup.find(id=i)
        if el:
            print(f"{i}: {el.get_text(strip=True)}")
        else:
            print(f"{i}: ⚠️ no encontrado en el HTML")

