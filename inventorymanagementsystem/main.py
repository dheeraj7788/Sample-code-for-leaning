from .inventory import InventoryService
from .models import Product


def main() -> None:
    inventory = InventoryService()
    inventory.add_product(Product("KB-101", "Keyboard", 10, 799.0))
    inventory.add_product(Product("MS-202", "Mouse", 5, 499.0))
    inventory.adjust_stock("KB-101", -2)
    for product in inventory.list_products():
        print(f"{product.sku}: {product.name}, stock={product.quantity}")
    print(f"Total inventory value: {inventory.total_inventory_value():.2f}")


if __name__ == "__main__":
    main()
