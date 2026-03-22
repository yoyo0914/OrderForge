def test_create_get_cancel_order_flow(client):
    create_payload = {
        "customer_id": "C001",
        "items": [{"sku": "SKU001", "qty": 2}],
        "shipping_address": "Taipei",
        "payment_method": "card",
        "coupon_code": "SPRING10",
    }

    create_resp = client.post("/orders", json=create_payload)
    assert create_resp.status_code == 201
    body = create_resp.json
    assert body["status"] == "created"
    assert body["currency"] == "TWD"
    assert set(body.keys()) == {
        "order_id",
        "status",
        "currency",
        "subtotal",
        "shipping_fee",
        "discount",
        "total",
    }

    order_id = body["order_id"]

    get_resp = client.get(f"/orders/{order_id}")
    assert get_resp.status_code == 200
    assert get_resp.json["order_id"] == order_id
    assert len(get_resp.json["items"]) == 1

    cancel_resp = client.post(f"/orders/{order_id}/cancel", json={"reason": "user_request"})
    assert cancel_resp.status_code == 200
    assert cancel_resp.json == {"order_id": order_id, "status": "cancelled"}
