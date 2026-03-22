def test_get_order_contract(client):
    payload = {
        "customer_id": "C001",
        "items": [{"sku": "SKU001", "qty": 1}],
        "shipping_address": "Taipei",
        "payment_method": "cash",
    }
    create_resp = client.post("/orders", json=payload)
    order_id = create_resp.json["order_id"]

    resp = client.get(f"/orders/{order_id}")
    assert resp.status_code == 200

    data = resp.json
    assert data["order_id"] == order_id
    assert data["customer_id"] == "C001"
    assert isinstance(data["items"], list)
    assert len(data["items"]) == 1
    assert set(data["items"][0].keys()) == {"sku", "qty", "unit_price", "line_total"}
