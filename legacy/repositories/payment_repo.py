from legacy.db import get_connection


class PaymentRepository:
    def create_payment(self, payment: dict) -> None:
        with get_connection() as conn:
            conn.execute(
                """
                INSERT INTO payments (
                    order_id, amount, method, paid, transaction_id, failure_reason, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    payment["order_id"],
                    payment["amount"],
                    payment["method"],
                    1 if payment["paid"] else 0,
                    payment.get("transaction_id"),
                    payment.get("failure_reason"),
                    payment["created_at"],
                ),
            )
