class ShippingService:
    def calculate_shipping_fee(self, subtotal: float) -> float:
        if subtotal >= 1500:
            return 0.0
        if subtotal >= 500:
            return 60.0
        return 100.0
