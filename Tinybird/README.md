# Tinybird: eventos de prueba

`send_events.py` envía a Tinybird eventos simulados de la FastAPI de usuarios
(método, ruta, usuario, código de estado, duración) mediante la Events API.
Sirve para mantener activo el cluster de prueba y para practicar pipes y endpoints.

## 1. Crear el data source
Crea en Tinybird un data source llamado `api_events` con el esquema de
`api_events.datasource` (puedes subir el archivo desde la UI o con la CLI).

## 2. Configurar y enviar
```bash
export TB_TOKEN="tu_token"          # token con permiso de escritura (append)
export TB_HOST="https://api.tinybird.co"   # cámbialo si tu región es otra
python send_events.py --dry-run     # ver ejemplos sin enviar
python send_events.py --count 500   # enviar 500 eventos
```
En Windows (PowerShell): `$env:TB_TOKEN="tu_token"`.

No subas nunca el token al repositorio.

## 3. Consultas para practicar
```sql
-- Peticiones por endpoint
SELECT method, path, count() AS hits
FROM api_events GROUP BY method, path ORDER BY hits DESC

-- Porcentaje de errores y latencia p95 por minuto
SELECT toStartOfMinute(timestamp) AS minute,
       countIf(status_code >= 400) / count() AS error_rate,
       quantile(0.95)(duration_ms) AS p95_ms
FROM api_events GROUP BY minute ORDER BY minute
```
