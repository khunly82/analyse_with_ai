# Shop

Application de gestion de commandes : API FastAPI + interface Angular. C'est le projet fil rouge du cours « Analyser avec l'IA ».

## Démarrage

Prérequis : Docker, Python 3.12+ avec `uv`, Node 20+.

```powershell
# 1. Base PostgreSQL (le port hôte est configurable si 5432 est déjà pris : $env:SHOP_DB_PORT = "5433")
docker compose up -d db

# 2. API (http://localhost:8000, documentation sur /docs)
cd backend
uv sync
uv run python -m app.seed
uv run fastapi dev app/main.py

# 3. Interface (http://localhost:4200), dans un autre terminal
cd frontend
npm install
npm start
```

Si le port de la base n'est pas 5432, définir `DATABASE_URL` avant de lancer le seed et l'API :
`$env:DATABASE_URL = "postgresql+psycopg://shop:shop@localhost:5433/shop"`.

## Tests

```powershell
cd backend ; uv run pytest
cd frontend ; npm run test:ci
```

## Logs de développement

L'API écrit une ligne JSON par requête dans `backend/logs/app.jsonl`.

## Comptes de base de données

- `shop` / `shop` : propriétaire de la base (utilisé par l'API)
- `lecture` / `lecture` : lecture seule (pour les outils d'analyse)
