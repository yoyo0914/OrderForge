from legacy.db import get_connection


class OrderRepository:
    def create_order(self, order: dict, items: list[dict]) -> None:
        with get_connection() as conn:
            conn.execute(
                """
                INSERT INTO orders (
                    order_id, customer_id, shipping_address, payment_method, status,
                    currency, subtotal, shipping_fee, discount, total, created_at, cancellation_reason
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    order["order_id"],
                    order["customer_id"],
                    order["shipping_address"],
                    order["payment_method"],
                    order["status"],
                    order["currency"],
                    order["subtotal"],
                    order["shipping_fee"],
                    order["discount"],
                    order["total"],
                    order["created_at"],
                    None,
                ),
            )
            for item in items:
                conn.execute(
                    """
                    INSERT INTO order_items (order_id, sku, qty, unit_price, line_total)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        order["order_id"],
                        item["sku"],
                        item["qty"],
                        item["unit_price"],
                        item["line_total"],
                    ),
                )

    def get_order(self, order_id: str) -> dict | None:
        with get_connection() as conn:
            order_row = conn.execute(
                "SELECT * FROM orders WHERE order_id = ?",
                (order_id,),
            ).fetchone()
            if order_row is None:
                return None

            item_rows = conn.execute(
                "SELECT sku, qty, unit_price, line_total FROM order_items WHERE order_id = ?",
                (order_id,),
            ).fetchall()

        order = dict(order_row)
        order["items"] = [dict(row) for row in item_rows]
        return order

    def cancel_order(self, order_id: str, reason: str) -> bool:
        with get_connection() as conn:
            cur = conn.execute(
                """
                UPDATE orders
                SET status = 'cancelled', cancellation_reason = ?
                WHERE order_id = ? AND status != 'cancelled'
                """,
                (reason, order_id),
            )
            return cur.rowcount > 0
