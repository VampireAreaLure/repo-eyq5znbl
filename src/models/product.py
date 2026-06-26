"""Product model module."""


class Product:
    """Represents a product in a catalog."""

    def __init__(self, name, price, quantity=0, category="general"):
        if not name or not isinstance(name, str):
            raise ValueError("Name must be a non-empty string")
        if not isinstance(price, (int, float)) or price < 0:
            raise ValueError("Price must be a non-negative number")
        if not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Quantity must be a non-negative integer")

        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category
        self._discount = 0.0

    @property
    def discount(self):
        """Get current discount percentage."""
        return self._discount

    def apply_discount(self, percentage):
        """Apply a discount percentage (0-100)."""
        if not isinstance(percentage, (int, float)):
            raise TypeError("Percentage must be a number")
        if percentage < 0 or percentage > 100:
            raise ValueError("Discount must be between 0 and 100")
        self._discount = percentage

    def remove_discount(self):
        """Remove any applied discount."""
        self._discount = 0.0

    @property
    def effective_price(self):
        """Calculate the price after discount."""
        return self.price * (1 - self._discount / 100)

    def is_in_stock(self):
        """Check if product is in stock."""
        return self.quantity > 0

    def add_stock(self, amount):
        """Add stock quantity."""
        if not isinstance(amount, int) or amount <= 0:
            raise ValueError("Amount must be a positive integer")
        self.quantity += amount

    def remove_stock(self, amount):
        """Remove stock quantity."""
        if not isinstance(amount, int) or amount <= 0:
            raise ValueError("Amount must be a positive integer")
        if amount > self.quantity:
            raise ValueError("Insufficient stock")
        self.quantity -= amount

    @property
    def total_value(self):
        """Calculate total inventory value."""
        return self.effective_price * self.quantity

    def to_dict(self):
        """Convert product to dictionary."""
        return {
            "name": self.name,
            "price": self.price,
            "quantity": self.quantity,
            "category": self.category,
            "discount": self._discount,
            "effective_price": self.effective_price,
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Product from a dictionary."""
        if not isinstance(data, dict):
            raise TypeError("Input must be a dictionary")
        product = cls(
            name=data.get("name", ""),
            price=data.get("price", 0),
            quantity=data.get("quantity", 0),
            category=data.get("category", "general"),
        )
        if "discount" in data:
            product.apply_discount(data["discount"])
        return product

    def __repr__(self):
        return f"Product(name='{self.name}', price={self.price})"

    def __eq__(self, other):
        if not isinstance(other, Product):
            return False
        return self.name == other.name and self.price == other.price
