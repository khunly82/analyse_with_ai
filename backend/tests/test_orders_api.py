def _payload(**overrides):
    payload = {
        "customer_id": 1,
        "billing_country": "BE",
        "shipping_country": "BE",
        "items": [{"product_id": 1, "quantity": 2}, {"product_id": 2, "quantity": 1}],
    }
    payload.update(overrides)
    return payload


def test_create_order_computes_totals(client):
    response = client.post("/api/orders", json=_payload())

    assert response.status_code == 201
    body = response.json()
    assert body["subtotal_cents"] == 1090
    assert body["vat_cents"] == 229
    assert body["total_cents"] == 1319
    assert [i["product_name"] for i in body["items"]] == ["Cahier A5", "Stylo bleu"]


def test_get_order(client):
    created = client.post("/api/orders", json=_payload()).json()

    response = client.get(f"/api/orders/{created['id']}")

    assert response.status_code == 200
    assert response.json()["customer_name"] == "Alice Dupont"


def test_get_unknown_order_returns_404(client):
    assert client.get("/api/orders/999").status_code == 404


def test_create_order_with_unknown_customer_returns_404(client):
    response = client.post("/api/orders", json=_payload(customer_id=42))

    assert response.status_code == 404


def test_list_orders(client):
    client.post("/api/orders", json=_payload())
    client.post("/api/orders", json=_payload(items=[{"product_id": 2, "quantity": 3}]))

    response = client.get("/api/orders")

    assert response.status_code == 200
    summaries = response.json()
    assert len(summaries) == 2
    assert summaries[0]["item_count"] == 3
