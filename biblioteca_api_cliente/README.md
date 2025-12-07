# Biblioteca - Arquitectura API + Cliente Flask

Este ZIP contiene 2 proyectos:

- `library_api/`: API REST (backend de datos) con CRUD de libros (JSON + HTTP status codes).
- `library_client/`: App Flask (cliente) que consume la API con `requests` y renderiza templates.

## Pasos rápidos (local)

### 1) Levanta la API
```bash
cd library_api
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python run_dev.py
```
API en: http://127.0.0.1:8001

### 2) Levanta el cliente
```bash
cd ..\library_client
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python run_dev.py
```
Cliente en: http://127.0.0.1:8000

> Si cambias el puerto de la API, actualiza `API_BASE_URL` en `library_client/.env`.
