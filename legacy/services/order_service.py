from datetime import datetime, UTC
from uuid import uuid4

from legacy.config import settings
from legacy.notifier import notify_order_cancelled, notify_order_created
from legacy.repositories.order_repo import OrderRepository
from legacy.repositories.payment_repo import PaymentRepository
from legacy.repositories.product_repo import ProductRepository
from legacy.services.inventory_service import InventoryError, InventoryService
from legacy.services.payment_service import PaymentService
from legacy.services.shipping_service import ShippingService


class OrderServiceError(Exception):
    pass


class OrderService:
    def __init__(self) -> None:
        self.order_repo = OrderRepository()
        self.product_repo = ProductRepository()
        self.payment_repo = PaymentRepository()
        self.inventory_service = InventoryService()
        self.shipping_service = ShippingService()
        self.payment_service = PaymentService()

    def create_order(self, payload: dict) -> dict:
        skus = [item["sku"] for item in payload["items"]]
        products = self.product_repo.get_products_by_skus(skus)

        try:
            normalized_items = self.inventory_service.ensure_and_reserve(products, payload["items"])
        except InventoryError as exc:
            raise OrderServiceError(str(exc)) from exc

        subtotal = float(sum(item["line_total"] for item in normalized_items))
        shipping_fee = self.shipping_service.calculate_shipping_fee(subtotal)
        discount = self._calculate_discount(subtotal, payload.get("coupon_code"))
        total = round(subtotal + shipping_fee - discount, 2)

        order_id = f"O{datetime.now(UTC).strftime('%Y%m%d')}{uuid4().hex[:8].upper()}"
        order = {
            "order_id": order_id,
            "customer_id": payload["customer_id"],
            "shipping_address": payload["shipping_address"],
            "payment_method": payload["payment_method"],
            "status": "created",
            "currency": settings.default_currency,
            "subtotal": subtotal,
            "shipping_fee": shipping_fee,
            "discount": discount,
            "total": total,
            "created_at": datetime.now(UTC).isoformat(),
        }

        self.order_repo.create_order(order, normalized_items)

        for item in normalized_items:
            self.product_repo.decrease_stock(item["sku"], item["qty"])

        payment = self.payment_service.charge(order_id, total, payload["payment_method"])
        self.payment_repo.create_payment(payment)

        notify_order_created(order_id, payload["customer_id"])

        return {
            "order_id": order_id,
            "status": "created",
            "currency": settings.default_currency,
            "subtotal": subtotal,
            "shipping_fee": shipping_fee,
            "discount": discount,
            "total": total,
        }

    def get_order(self, order_id: str) -> dict | None:
        return self.order_repo.get_order(order_id)

    def cancel_order(self, order_id: str, reason: str) -> dict | None:
        existing = self.order_repo.get_order(order_id)
        if existing is None:
            return None

        if existing["status"] == "cancelled":
            return {"order_id": order_id, "status": "cancelled"}

        ok = self.order_repo.cancel_order(order_id, reason)
        if not ok:
            raise OrderServiceError("Failed to cancel order")

        for item in existing["items"]:
            self.product_repo.increase_stock(item["sku"], item["qty"])

        notify_order_cancelled(order_id, reason)
        return {"order_id": order_id, "status": "cancelled"}

    def _calculate_discount(self, subtotal: float, coupon_code: str | None) -> float:
        if coupon_code == "SPRING10":
            return round(subtotal * 0.1, 2)
        return 0.0
