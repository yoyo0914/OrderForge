from typing import Any


class ValidationError(Exception):
    pass


def validate_create_order_payload(payload: dict[str, Any]) -> dict[str, Any]:
    required_fields = ["customer_id", "items", "shipping_address", "payment_method"]
    missing = [field for field in required_fields if field not in payload]
    if missing:
        raise ValidationError(f"Missing required fields: {', '.join(missing)}")

    items = payload.get("items")
    if not isinstance(items, list) or len(items) == 0:
        raise ValidationError("items must be a non-empty list")

    for item in items:
        if not isinstance(item, dict):
            raise ValidationError("each item must be an object")
        if "sku" not in item or "qty" not in item:
            raise ValidationError("each item must include sku and qty")
        if not isinstance(item["qty"], int) or item["qty"] <= 0:
            raise ValidationError("qty must be a positive integer")

    payment_method = payload.get("payment_method")
    if payment_method not in {"card", "cash", "transfer"}:
        raise ValidationError("payment_method must be one of: card, cash, transfer")

    coupon_code = payload.get("coupon_code")
    if coupon_code is not None and not isinstance(coupon_code, str):
        raise ValidationError("coupon_code must be a string when provided")

    return payload


def validate_cancel_payload(payload: dict[str, Any]) -> dict[str, Any]:
    reason = payload.get("reason")
    if not reason or not isinstance(reason, str):
        raise ValidationError("reason is required and must be a string")
    return payload
