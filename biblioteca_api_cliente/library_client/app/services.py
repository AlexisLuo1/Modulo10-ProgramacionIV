import requests

class ApiError(Exception):
    def __init__(self, message, status_code=None, payload=None):
        super().__init__(message)
        self.status_code = status_code
        self.payload = payload or {}

def api_request(method, url, timeout=6, json=None, headers=None):
    headers = headers or {}
    try:
        r = requests.request(method, url, json=json, headers=headers, timeout=timeout)
    except requests.Timeout:
        raise ApiError("Tiempo de espera agotado al conectar con la API.")
    except requests.RequestException as e:
        raise ApiError(f"Error de red al conectar con la API: {e}")

    data = None
    try:
        data = r.json()
    except ValueError:
        data = None

    if r.status_code >= 400:
        msg = "La API devolvió un error."
        if isinstance(data, dict) and data.get("message"):
            msg = data["message"]
        raise ApiError(msg, status_code=r.status_code, payload=(data if isinstance(data, dict) else {}))

    return data, r.status_code
