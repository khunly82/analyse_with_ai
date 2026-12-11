"""Remplit la base de développement : `uv run python -m app.seed` (efface les données)."""

import random
from datetime import UTC, date, datetime, timedelta

from app.database import SessionLocal, engine
from app.models import Base, Customer, Order, OrderItem, Product, TaxRate

CUSTOMERS = [
    ("Alice Dupont", "alice@example.com", "BE"),
    ("Bruno Martin", "bruno@example.com", "FR"),
    ("Clara Schmidt", "clara@example.com", "DE"),
    ("David Peeters", "david@example.com", "BE"),
    ("Emma Laurent", "emma@example.com", "FR"),
]

PRODUCTS = [
    ("Cahier A5", "Cahier <b>200 pages</b>, papier recyclé.", 450),
    ("Stylo bille bleu", "Stylo à <i>encre gel</i>, pointe 0,7 mm.", 190),
    ("Classeur à anneaux", "Classeur rigide, 4 anneaux.", 620),
    ("Agrafeuse de bureau", "Agrafeuse métal, 25 feuilles.", 1290),
    ("Lampe LED", "Lampe de bureau, lumière <b>neutre</b>.", 2490),
    ("Clavier compact", "Clavier AZERTY belge, sans fil.", 3990),
    ("Souris ergonomique", "Souris verticale, 6 boutons.", 3190),
    ("Tapis de souris", "Tapis en tissu, 30 x 25 cm.", 790),
    ('Sac à dos 15"', "Sac pour ordinateur portable 15 pouces.", 4590),
    ("Bouteille isotherme", "Inox, 500 ml, garde le chaud 12 h.", 1890),
    ("Carnet à spirale", "Carnet <i>petits carreaux</i>, 100 pages.", 380),
    (
        "Stylo édition limitée",
        'Série numérotée <img src="x" onerror="alert(\'xss\')">',
        1490,
    ),
]

TAX_RATES = [
    ("BE", 21, date(2020, 1, 1), "Taux normal"),
    ("FR", 20, date(2020, 1, 1), "Taux normal"),
    ("DE", 19, date(2020, 1, 1), "Taux normal"),
    ("NL", 21, date(2020, 1, 1), "Taux normal"),
    ("LU", 17, date(2020, 1, 1), "Taux normal"),
]

COUNTRIES = ["BE", "FR", "DE", "NL", "LU"]


def seed() -> None:
    rng = random.Random(42)
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    with SessionLocal() as db:
        customers = [Customer(name=n, email=e, country=c) for n, e, c in CUSTOMERS]
        products = [Product(name=n, description=d, price_cents=p) for n, d, p in PRODUCTS]
        db.add_all(customers)
        db.add_all(products)
        db.add_all(
            TaxRate(country_code=c, rate_percent=r, valid_from=f, note=n)
            for c, r, f, n in TAX_RATES
        )
        db.flush()

        now = datetime.now(UTC)
        for i in range(60):
            customer = rng.choice(customers)
            shipping = customer.country if rng.random() < 0.8 else rng.choice(COUNTRIES)
            order = Order(
                customer_id=customer.id,
                billing_country=customer.country,
                shipping_country=shipping,
                discount_percent=rng.choice([0, 0, 0, 5, 10, 15]),
                created_at=now - timedelta(days=60 - i, hours=rng.randint(0, 23)),
            )
            for product in rng.sample(products, rng.randint(1, 5)):
                order.items.append(
                    OrderItem(
                        product_id=product.id,
                        quantity=rng.randint(1, 4),
                        unit_price_cents=product.price_cents,
                    )
                )
            db.add(order)

        # Une commande brouillon sans aucune ligne
        db.add(
            Order(
                customer_id=customers[0].id,
                billing_country="BE",
                shipping_country="BE",
                status="draft",
                created_at=now,
            )
        )
        db.commit()
    print("Base remplie : 5 clients, 12 produits, 61 commandes.")


if __name__ == "__main__":
    seed()
