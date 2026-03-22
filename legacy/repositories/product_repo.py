from legacy.db import get_connection


class ProductRepository:
    def get_products_by_skus(self, skus: list[str]) -> dict[str, dict]:
        if not skus:
            return {}

        placeholders = ",".join("?" for _ in skus)
        query = f"SELECT sku, name, unit_price, stock FROM products WHERE sku IN ({placeholders})"
        with get_connection() as conn:
            rows = conn.execute(query, skus).fetchall()

        return {
            row["sku"]: {
                "sku": row["sku"],
                "name": row["name"],
                "unit_price": row["unit_price"],
                "stock": row["stock"],
            }
            for row in rows
        }

    def decrease_stock(self, sku: str, qty: int) -> None:
        with get_connection() as conn:
            conn.execute(
                "UPDATE products SET stock = stock - ? WHERE sku = ?",
                (qty, sku),
            )

    def increase_stock(self, sku: str, qty: int) -> None:
        with get_connection() as conn:
            conn.execute(
                "UPDATE products SET stock = stock + ? WHERE sku = ?",
                (qty, sku),
            )

    def upsert_product(self, sku: str, name: str, unit_price: float, stock: int) -> None:
        with get_connection() as conn:
            conn.execute(
                """
                INSERT INTO products (sku, name, unit_price, stock)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(sku) DO UPDATE SET
                    name = excluded.name,
                    unit_price = excluded.unit_price,
                    stock = excluded.stock
                """,
                (sku, name, unit_price, stock),
            )
