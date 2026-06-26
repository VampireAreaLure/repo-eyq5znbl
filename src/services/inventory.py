"""Inventory service module."""

from src.models.product import Product


class InventoryService:
    """Manages product inventory."""

    def __init__(self):
        self._products = {}

    def add_product(self, product):
        """Add a product to inventory."""
        if not isinstance(product, Product):
            raise TypeError("Must provide a Product instance")
        if product.name in self._products:
            raise ValueError(f"Product '{product.name}' already exists")
        self._products[product.name] = product

    def remove_product(self, name):
        """Remove a product from inventory."""
        if name not in self._products:
            raise KeyError(f"Product '{name}' not found")
        del self._products[name]

    def get_product(self, name):
        """Get a product by name."""
        if name not in self._products:
            raise KeyError(f"Product '{name}' not found")
        return self._products[name]

    def list_products(self):
        """List all products."""
        return list(self._products.values())

    def search_by_category(self, category):
        """Search products by category."""
        return [p for p in self._products.values() if p.category == category]

    def get_in_stock(self):
        """Get all products that are in stock."""
        return [p for p in self._products.values() if p.is_in_stock()]

    def get_out_of_stock(self):
        """Get all products that are out of stock."""
        return [p for p in self._products.values() if not p.is_in_stock()]

    def total_inventory_value(self):
        """Calculate total value of all inventory."""
        return sum(p.total_value for p in self._products.values())

    def restock(self, name, amount):
        """Restock a product."""
        product = self.get_product(name)
        product.add_stock(amount)

    def sell(self, name, amount):
        """Sell a product (remove from stock)."""
        product = self.get_product(name)
        product.remove_stock(amount)

    @property
    def product_count(self):
        """Get total number of products."""
        return len(self._products)

    def get_low_stock(self, threshold=5):
        """Get products with stock below threshold."""
        return [p for p in self._products.values() if p.quantity <= threshold and p.quantity > 0]

    def apply_category_discount(self, category, percentage):
        """Apply discount to all products in a category."""
        products = self.search_by_category(category)
        for product in products:
            product.apply_discount(percentage)
        return len(products)
