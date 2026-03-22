class InventoryError(Exception):
    pass


class InventoryService:
    def ensure_and_reserve(self, products: dict[str, dict], requested_items: list[dict]) -> list[dict]:
        normalized_items: list[dict] = []

        for req_item in requested_items:
            sku = req_item["sku"]
            qty = req_item["qty"]
            product = products.get(sku)
            if product is None:
                raise InventoryError(f"Unknown SKU: {sku}")
            if product["stock"] < qty:
                raise InventoryError(f"Insufficient stock for SKU: {sku}")

            normalized_items.append(
                {
                    "sku": sku,
                    "qty": qty,
                    "unit_price": float(product["unit_price"]),
                    "line_total": float(product["unit_price"]) * qty,
                }
            )

        return normalized_items
