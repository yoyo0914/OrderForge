def test_cancel_order_contract(client):
    payload = {
        "customer_id": "C001",
        "items": [{"sku": "SKU002", "qty": 1}],
        "shipping_address": "Taichung",
        "payment_method": "transfer",
    }
    create_resp = client.post("/orders", json=payload)
    order_id = create_resp.json["order_id"]

    resp = client.post(f"/orders/{order_id}/cancel", json={"reason": "user_request"})
    assert resp.status_code == 200
    assert resp.json == {"order_id": order_id, "status": "cancelled"}
