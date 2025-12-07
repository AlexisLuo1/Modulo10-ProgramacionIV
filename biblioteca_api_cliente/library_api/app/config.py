import os

class Config:
    SECRET_KEY = os.getenv("API_SECRET_KEY", "dev-secret")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///library_api.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
