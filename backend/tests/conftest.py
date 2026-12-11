import os

# Doit être défini avant l'import de l'application : les tests tournent sur SQLite en mémoire.
os.environ["DATABASE_URL"] = "sqlite://"
os.environ["LOG_FILE"] = os.path.join(os.environ.get("TEMP", "."), "shop-tests.jsonl")

from datetime import date

import pytest
from fastapi.testclient import TestClient

from app.database import SessionLocal, engine
from app.main import app
from app.models import Base, Customer, Product, TaxRate


@pytest.fixture(autouse=True)
def database():
    Base.metadata.create_all(engine)
    with SessionLocal() as db:
        db.add_all(
            [
                Customer(id=1, name="Alice Dupont", email="alice@example.com", country="BE"),
                Product(id=1, name="Cahier A5", description="Cahier", price_cents=450),
                Product(id=2, name="Stylo bleu", description="Stylo", price_cents=190),
                TaxRate(country_code="BE", rate_percent=21, valid_from=date(2020, 1, 1)),
                TaxRate(country_code="FR", rate_percent=20, valid_from=date(2020, 1, 1)),
            ]
        )
        db.commit()
    yield
    Base.metadata.drop_all(engine)


@pytest.fixture
def client():
    return TestClient(app)
