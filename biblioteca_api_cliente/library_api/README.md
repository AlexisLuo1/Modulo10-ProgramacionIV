# Library API (Backend REST)

## Instalación
```bash
cd library_api
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
# source venv/bin/activate
pip install -r requirements.txt
copy .env.example .env   # Windows (o usa: cp .env.example .env)
```

## Ejecutar en desarrollo
```bash
python run_dev.py
```

## Ejecutar en producción (Gunicorn)
```bash
gunicorn -w 2 -b 0.0.0.0:8001 wsgi:app
```

## Endpoints
- GET    /books
- GET    /books/<id>
- POST   /books
- PUT    /books/<id>
- DELETE /books/<id>
- GET    /health
