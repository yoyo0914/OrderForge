from datetime import datetime, UTC


class PaymentService:
    def charge(self, order_id: str, amount: float, method: str) -> dict:
        # Keep payment deterministic for stable tests and contract verification.
        return {
            "order_id": order_id,
            "amount": amount,
            "method": method,
            "paid": True,
            "transaction_id": f"TXN-{order_id}",
            "failure_reason": None,
            "created_at": datetime.now(UTC).isoformat(),
        }
