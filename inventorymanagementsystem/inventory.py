from .models import Product


class InventoryError(ValueError):
    """Raised when an inventory operation cannot be completed."""


class InventoryService:
    """Manage products in memory, indexed by SKU."""

    def __init__(self) -> None:
        self._products: dict[str, Product] = {}

    def add_product(self, product: Product) -> None:
        if not product.sku.strip() or not product.name.strip():
            raise InventoryError("SKU and name are required")
        if product.quantity < 0 or product.unit_price < 0:
            raise InventoryError("Quantity and price must be non-negative")
        if product.sku in self._products:
            raise InventoryError("SKU already exists")
        self._products[product.sku] = product

    def get_product(self, sku: str) -> Product:
        try:
            return self._products[sku]
        except KeyError as exc:
            raise InventoryError("Product not found") from exc

    def list_products(self) -> list[Product]:
        return list(self._products.values())

    def adjust_stock(self, sku: str, change: int) -> Product:
        current = self.get_product(sku)
        updated_quantity = current.quantity + change
        if updated_quantity < 0:
            raise InventoryError("Insufficient stock")
        updated = Product(current.sku, current.name, updated_quantity, current.unit_price)
        self._products[sku] = updated
        return updated

    def total_inventory_value(self) -> float:
        return sum(p.quantity * p.unit_price for p in self._products.values())
