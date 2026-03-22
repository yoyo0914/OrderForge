def test_create_order_contract(client):
    payload = {
        "customer_id": "C001",
        "items": [{"sku": "SKU001", "qty": 2}],
        "shipping_address": "Taipei",
        "payment_method": "card",
        "coupon_code": "SPRING10",
    }

    resp = client.post("/orders", json=payload)
    assert resp.status_code == 201

    data = resp.json
    assert isinstance(data["order_id"], str)
    assert data["status"] == "created"
    assert data["currency"] == "TWD"
    assert isinstance(data["subtotal"], (int, float))
    assert isinstance(data["shipping_fee"], (int, float))
    assert isinstance(data["discount"], (int, float))
    assert isinstance(data["total"], (int, float))
