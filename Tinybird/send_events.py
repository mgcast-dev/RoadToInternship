"""Envía eventos de prueba a Tinybird usando la Events API.

Simula peticiones a la FastAPI de usuarios (GET/POST/PUT/DELETE /users/...)
para dos cosas:
  1. Reactivar y mantener activo el cluster de prueba (ingerir datos).
  2. Tener datos con los que practicar pipes y endpoints en Tinybird.

Solo usa la librería estándar de Python: no hay que instalar nada.

Configuración (variables de entorno):
  TB_TOKEN       Token de Tinybird con permiso de escritura (obligatorio).
  TB_HOST        URL de la API de tu región. Por defecto https://api.tinybird.co
                 Cópiala de tu panel de Tinybird si tu región es otra.
  TB_DATASOURCE  Nombre del data source. Por defecto "api_events".

Uso:
  python send_events.py                 # envía 100 eventos
  python send_events.py --count 500     # envía 500 eventos
  python send_events.py --dry-run       # muestra los eventos sin enviarlos
"""

import argparse
import json
import os
import random
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

DEFAULT_HOST = "https://api.tinybird.co"
DEFAULT_DATASOURCE = "api_events"
BATCH_SIZE = 1000  # eventos por petición HTTP

# (método, ruta, códigos de estado posibles con su peso)
ENDPOINTS = [
    ("GET", "/", [(200, 1.0)]),
    ("GET", "/users/{id}", [(200, 0.85), (404, 0.15)]),
    ("POST", "/users/{id}", [(201, 0.8), (400, 0.15), (422, 0.05)]),
    ("PUT", "/users/{id}", [(200, 0.9), (404, 0.1)]),
    ("DELETE", "/users/{id}", [(200, 0.85), (404, 0.15)]),
    ("GET", "/users/search/", [(200, 0.7), (404, 0.3)]),
]
ENDPOINT_WEIGHTS = [5, 40, 15, 15, 10, 15]


def make_event(now: datetime) -> dict:
    method, path, statuses = random.choices(ENDPOINTS, weights=ENDPOINT_WEIGHTS)[0]
    user_id = random.randint(1, 99)
    status = random.choices(
        [code for code, _ in statuses], weights=[w for _, w in statuses]
    )[0]
    # Eventos repartidos en la última hora para que las gráficas tengan forma
    ts = now - timedelta(seconds=random.randint(0, 3600))
    return {
        "timestamp": ts.strftime("%Y-%m-%d %H:%M:%S.%f")[:-3],
        "method": method,
        "path": path,
        "user_id": user_id if "{id}" in path else 0,
        "status_code": status,
        "duration_ms": round(random.lognormvariate(3, 0.6), 2),
    }


def send_batch(host: str, token: str, datasource: str, events: list[dict]) -> None:
    url = f"{host.rstrip('/')}/v0/events?" + urllib.parse.urlencode({"name": datasource})
    body = "\n".join(json.dumps(e) for e in events).encode("utf-8")  # NDJSON
    req = urllib.request.Request(
        url,
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/x-ndjson",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        print(f"  HTTP {resp.status}: {resp.read().decode('utf-8', 'replace')}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Envía eventos de prueba a Tinybird")
    parser.add_argument("--count", type=int, default=100, help="número de eventos (100)")
    parser.add_argument("--dry-run", action="store_true", help="no envía, solo muestra")
    args = parser.parse_args()

    if args.count < 1:
        parser.error("--count debe ser al menos 1")

    host = os.environ.get("TB_HOST", DEFAULT_HOST)
    datasource = os.environ.get("TB_DATASOURCE", DEFAULT_DATASOURCE)
    token = os.environ.get("TB_TOKEN")

    now = datetime.now(timezone.utc)
    events = [make_event(now) for _ in range(args.count)]

    if args.dry_run:
        for e in events[:5]:
            print(json.dumps(e))
        print(f"... ({len(events)} eventos generados, no se ha enviado nada)")
        return 0

    if not token:
        print("Error: define la variable de entorno TB_TOKEN con tu token de Tinybird.")
        return 1

    print(f"Enviando {len(events)} eventos a '{datasource}' en {host}")
    try:
        for i in range(0, len(events), BATCH_SIZE):
            send_batch(host, token, datasource, events[i : i + BATCH_SIZE])
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")
        print(f"Error HTTP {e.code}: {detail}")
        if e.code in (401, 403):
            print("Revisa que el token sea correcto y tenga permiso de escritura (append).")
        elif e.code == 404:
            print("Revisa TB_HOST (región) y que exista el data source.")
        return 1
    except urllib.error.URLError as e:
        print(f"No se pudo conectar con {host}: {e.reason}")
        return 1

    print("Listo.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
