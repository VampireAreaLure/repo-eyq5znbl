"""Comprehensive tests for InventoryService."""

import pytest

from src.models.product import Product
from src.services.inventory import InventoryService


@pytest.fixture
def service():
    return InventoryService()


@pytest.fixture
def stocked_service():
    svc = InventoryService()
    svc.add_product(Product("Laptop", 999.99, quantity=10, category="electronics"))
    svc.add_product(Product("Mouse", 29.99, quantity=50, category="electronics"))
    svc.add_product(Product("Desk", 199.99, quantity=3, category="furniture"))
    svc.add_product(Product("Pen", 1.99, quantity=100, category="stationery"))
    svc.add_product(Product("Notebook", 4.99, quantity=0, category="stationery"))
    return svc


class TestAddProduct:
    def test_add_product(self, service):
        product = Product("Widget", 9.99, quantity=5)
        service.add_product(product)
        assert service.product_count == 1

    def test_add_duplicate_product(self, service):
        product = Product("Widget", 9.99)
        service.add_product(product)
        with pytest.raises(ValueError):
            service.add_product(Product("Widget", 19.99))

    def test_add_invalid_type(self, service):
        with pytest.raises(TypeError):
            service.add_product("not a product")


class TestRemoveProduct:
    def test_remove_product(self, stocked_service):
        stocked_service.remove_product("Laptop")
        assert stocked_service.product_count == 4

    def test_remove_nonexistent_product(self, service):
        with pytest.raises(KeyError):
            service.remove_product("Nonexistent")


class TestGetProduct:
    def test_get_product(self, stocked_service):
        product = stocked_service.get_product("Laptop")
        assert product.name == "Laptop"
        assert product.price == 999.99

    def test_get_nonexistent_product(self, service):
        with pytest.raises(KeyError):
            service.get_product("Nonexistent")


class TestListProducts:
    def test_list_products(self, stocked_service):
        products = stocked_service.list_products()
        assert len(products) == 5

    def test_list_empty(self, service):
        assert service.list_products() == []


class TestSearchByCategory:
    def test_search_by_category(self, stocked_service):
        electronics = stocked_service.search_by_category("electronics")
        assert len(electronics) == 2

    def test_search_nonexistent_category(self, stocked_service):
        result = stocked_service.search_by_category("food")
        assert result == []


class TestStockQueries:
    def test_get_in_stock(self, stocked_service):
        in_stock = stocked_service.get_in_stock()
        assert len(in_stock) == 4

    def test_get_out_of_stock(self, stocked_service):
        out_of_stock = stocked_service.get_out_of_stock()
        assert len(out_of_stock) == 1
        assert out_of_stock[0].name == "Notebook"

    def test_get_low_stock(self, stocked_service):
        low_stock = stocked_service.get_low_stock(threshold=5)
        assert len(low_stock) == 1
        assert low_stock[0].name == "Desk"


class TestInventoryValue:
    def test_total_inventory_value(self, stocked_service):
        total = stocked_service.total_inventory_value()
        expected = (999.99 * 10) + (29.99 * 50) + (199.99 * 3) + (1.99 * 100) + 0
        assert total == pytest.approx(expected)

    def test_empty_inventory_value(self, service):
        assert service.total_inventory_value() == 0


class TestRestockAndSell:
    def test_restock(self, stocked_service):
        stocked_service.restock("Laptop", 5)
        product = stocked_service.get_product("Laptop")
        assert product.quantity == 15

    def test_sell(self, stocked_service):
        stocked_service.sell("Mouse", 10)
        product = stocked_service.get_product("Mouse")
        assert product.quantity == 40

    def test_sell_insufficient_stock(self, stocked_service):
        with pytest.raises(ValueError):
            stocked_service.sell("Desk", 100)


class TestCategoryDiscount:
    def test_apply_category_discount(self, stocked_service):
        count = stocked_service.apply_category_discount("electronics", 10)
        assert count == 2
        laptop = stocked_service.get_product("Laptop")
        assert laptop.effective_price == pytest.approx(899.991)

    def test_apply_discount_no_matching_category(self, stocked_service):
        count = stocked_service.apply_category_discount("food", 10)
        assert count == 0
