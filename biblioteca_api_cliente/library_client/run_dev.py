import os
from dotenv import load_dotenv
from app import create_app

load_dotenv()

app = create_app()

if __name__ == "__main__":
    host = os.getenv("CLIENT_HOST", "127.0.0.1")
    port = int(os.getenv("CLIENT_PORT", "8000"))
    app.run(host=host, port=port, debug=True)
