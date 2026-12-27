from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    quantity: int
    unit_price: float
