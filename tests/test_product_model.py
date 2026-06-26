"""Comprehensive tests for Product model."""

import pytest

from src.models.product import Product


class TestProductInit:
    def test_create_product_basic(self):
        product = Product("Widget", 9.99)
        assert product.name == "Widget"
        assert product.price == 9.99
        assert product.quantity == 0
        assert product.category == "general"

    def test_create_product_full(self):
        product = Product("Laptop", 999.99, quantity=10, category="electronics")
        assert product.name == "Laptop"
        assert product.price == 999.99
        assert product.quantity == 10
        assert product.category == "electronics"

    def test_invalid_name(self):
        with pytest.raises(ValueError):
            Product("", 9.99)
        with pytest.raises(ValueError):
            Product(None, 9.99)

    def test_invalid_price(self):
        with pytest.raises(ValueError):
            Product("Widget", -1.0)
        with pytest.raises(ValueError):
            Product("Widget", "free")

    def test_invalid_quantity(self):
        with pytest.raises(ValueError):
            Product("Widget", 9.99, quantity=-1)
        with pytest.raises(ValueError):
            Product("Widget", 9.99, quantity=1.5)


class TestProductDiscount:
    def test_apply_discount(self):
        product = Product("Widget", 100.0)
        product.apply_discount(20)
        assert product.discount == 20
        assert product.effective_price == 80.0

    def test_apply_zero_discount(self):
        product = Product("Widget", 100.0)
        product.apply_discount(0)
        assert product.effective_price == 100.0

    def test_apply_full_discount(self):
        product = Product("Widget", 100.0)
        product.apply_discount(100)
        assert product.effective_price == 0.0

    def test_invalid_discount_too_high(self):
        product = Product("Widget", 100.0)
        with pytest.raises(ValueError):
            product.apply_discount(101)

    def test_invalid_discount_negative(self):
        product = Product("Widget", 100.0)
        with pytest.raises(ValueError):
            product.apply_discount(-10)

    def test_invalid_discount_type(self):
        product = Product("Widget", 100.0)
        with pytest.raises(TypeError):
            product.apply_discount("twenty")

    def test_remove_discount(self):
        product = Product("Widget", 100.0)
        product.apply_discount(25)
        product.remove_discount()
        assert product.discount == 0.0
        assert product.effective_price == 100.0


class TestProductStock:
    def test_is_in_stock(self):
        product = Product("Widget", 9.99, quantity=5)
        assert product.is_in_stock() is True

    def test_is_not_in_stock(self):
        product = Product("Widget", 9.99, quantity=0)
        assert product.is_in_stock() is False

    def test_add_stock(self):
        product = Product("Widget", 9.99, quantity=5)
        product.add_stock(10)
        assert product.quantity == 15

    def test_add_stock_invalid(self):
        product = Product("Widget", 9.99)
        with pytest.raises(ValueError):
            product.add_stock(0)
        with pytest.raises(ValueError):
            product.add_stock(-5)
        with pytest.raises(ValueError):
            product.add_stock(1.5)

    def test_remove_stock(self):
        product = Product("Widget", 9.99, quantity=10)
        product.remove_stock(3)
        assert product.quantity == 7

    def test_remove_stock_insufficient(self):
        product = Product("Widget", 9.99, quantity=2)
        with pytest.raises(ValueError):
            product.remove_stock(5)

    def test_remove_stock_invalid(self):
        product = Product("Widget", 9.99, quantity=10)
        with pytest.raises(ValueError):
            product.remove_stock(0)
        with pytest.raises(ValueError):
            product.remove_stock(-1)


class TestProductValue:
    def test_total_value(self):
        product = Product("Widget", 10.0, quantity=5)
        assert product.total_value == 50.0

    def test_total_value_with_discount(self):
        product = Product("Widget", 10.0, quantity=5)
        product.apply_discount(10)
        assert product.total_value == 45.0

    def test_total_value_zero_quantity(self):
        product = Product("Widget", 10.0, quantity=0)
        assert product.total_value == 0.0


class TestProductSerialization:
    def test_to_dict(self):
        product = Product("Widget", 9.99, quantity=5, category="tools")
        product.apply_discount(10)
        d = product.to_dict()
        assert d["name"] == "Widget"
        assert d["price"] == 9.99
        assert d["quantity"] == 5
        assert d["category"] == "tools"
        assert d["discount"] == 10
        assert d["effective_price"] == pytest.approx(8.991)

    def test_from_dict(self):
        data = {
            "name": "Gadget",
            "price": 19.99,
            "quantity": 3,
            "category": "electronics",
            "discount": 15,
        }
        product = Product.from_dict(data)
        assert product.name == "Gadget"
        assert product.price == 19.99
        assert product.quantity == 3
        assert product.category == "electronics"
        assert product.discount == 15

    def test_from_dict_invalid_type(self):
        with pytest.raises(TypeError):
            Product.from_dict("not a dict")

    def test_roundtrip(self):
        product = Product("Widget", 9.99, quantity=5, category="tools")
        product.apply_discount(10)
        data = product.to_dict()
        restored = Product.from_dict(data)
        assert restored.name == product.name
        assert restored.price == product.price
        assert restored.quantity == product.quantity


class TestProductDunder:
    def test_repr(self):
        product = Product("Widget", 9.99)
        assert "Widget" in repr(product)
        assert "9.99" in repr(product)

    def test_equality(self):
        p1 = Product("Widget", 9.99)
        p2 = Product("Widget", 9.99)
        assert p1 == p2

    def test_inequality(self):
        p1 = Product("Widget", 9.99)
        p2 = Product("Gadget", 19.99)
        assert p1 != p2

    def test_equality_with_non_product(self):
        product = Product("Widget", 9.99)
        assert product != "not a product"
