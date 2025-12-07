from flask import Flask
from dotenv import load_dotenv
from .config import Config
from .routes import bp

def create_app():
    load_dotenv()  # carga .env si existe
    app = Flask(__name__)
    app.config.from_object(Config)
    app.register_blueprint(bp)
    return app
