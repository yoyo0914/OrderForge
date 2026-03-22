from legacy.services.order_service import OrderService


def test_discount_rule_spring10():
    service = OrderService()
    assert service._calculate_discount(1000.0, "SPRING10") == 100.0
    assert service._calculate_discount(1000.0, None) == 0.0
