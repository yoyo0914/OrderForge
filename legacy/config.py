import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_name: str = "order-api"
    database_path: str = os.getenv("DATABASE_PATH", "order_api.db")
    default_currency: str = "TWD"
    tax_rate: float = 0.05


settings = Settings()
