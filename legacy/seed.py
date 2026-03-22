from legacy.db import init_db
from legacy.repositories.product_repo import ProductRepository


def seed_data() -> None:
    init_db()
    repo = ProductRepository()
    repo.upsert_product("SKU001", "Keyboard", 500.0, 20)
    repo.upsert_product("SKU002", "Mouse", 300.0, 30)
    repo.upsert_product("SKU003", "Monitor", 2500.0, 10)


if __name__ == "__main__":
    seed_data()
    print("Seed completed")
