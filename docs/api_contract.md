# API Contract

This contract is stable and should not change during refactoring.

## GET /health

Response 200:

```json
{"ok": true, "service": "order-api"}
```

## POST /orders

Request:

```json
{
  "customer_id": "C001",
  "items": [{"sku": "SKU001", "qty": 2}],
  "shipping_address": "Taipei",
  "payment_method": "card",
  "coupon_code": "SPRING10"
}
```

Response 201:

```json
{
  "order_id": "O20260322XXXXXXXX",
  "status": "created",
  "currency": "TWD",
  "subtotal": 1000,
  "shipping_fee": 60,
  "discount": 100,
  "total": 960
}
```

## GET /orders/<order_id>

Response 200 includes order fields plus `items`.

## POST /orders/<order_id>/cancel

Request:

```json
{"reason": "user_request"}
```

Response 200:

```json
{"order_id": "O20260322XXXXXXXX", "status": "cancelled"}
```
