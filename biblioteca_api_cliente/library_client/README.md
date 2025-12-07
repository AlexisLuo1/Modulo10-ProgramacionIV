# Library Client (Flask) - Consumidor de la API

## Instalación
```bash
cd library_client
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
# source venv/bin/activate
pip install -r requirements.txt
copy .env.example .env   # Windows (o: cp .env.example .env)
```

## Ejecutar en desarrollo
```bash
python run_dev.py
```

## Ejecutar en producción (Gunicorn)
```bash
gunicorn -w 2 -b 0.0.0.0:8000 wsgi:app
```

> Asegúrate de que la API esté corriendo y que `API_BASE_URL` en `.env` apunte a ella.
