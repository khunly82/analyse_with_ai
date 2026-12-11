import os

DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql+psycopg://shop:shop@localhost:5432/shop")
CORS_ORIGINS = ["http://localhost:4200"]
LOG_FILE = os.environ.get("LOG_FILE", "logs/app.jsonl")
