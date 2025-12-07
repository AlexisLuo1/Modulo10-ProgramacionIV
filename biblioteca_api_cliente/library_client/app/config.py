import os

class Config:
    SECRET_KEY = os.getenv("CLIENT_SECRET_KEY", "dev-secret")
    API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8001").rstrip("/")
    REQUEST_TIMEOUT = float(os.getenv("REQUEST_TIMEOUT", "6"))
