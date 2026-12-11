def test_list_products(client):
    response = client.get("/api/products")

    assert response.status_code == 200
    assert [p["name"] for p in response.json()] == ["Cahier A5", "Stylo bleu"]


def test_get_product(client):
    response = client.get("/api/products/1")

    assert response.status_code == 200
    assert response.json()["price_cents"] == 450


def test_get_unknown_product_returns_404(client):
    assert client.get("/api/products/999").status_code == 404


def test_search_products(client):
    response = client.get("/api/products/search", params={"q": "stylo"})

    assert response.status_code == 200
    assert [p["name"] for p in response.json()] == ["Stylo bleu"]


def test_top_products(client):
    client.post(
        "/api/orders",
        json={
            "customer_id": 1,
            "billing_country": "BE",
            "shipping_country": "BE",
            "items": [{"product_id": 2, "quantity": 5}, {"product_id": 1, "quantity": 1}],
        },
    )

    response = client.get("/api/stats/top-products")

    assert response.status_code == 200
    assert response.json()[0] == {"product_name": "Stylo bleu", "units_sold": 5}
