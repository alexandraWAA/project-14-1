import pytest
from main import Product, Category


def test_product_initialization():
    """Тест инициализации продукта"""
    product = Product("Test", "Test Description", 100, 10)
    assert product.name == "Test"
    assert product.description == "Test Description"
    assert product.price == 100
    assert product.quantity == 10


def test_product_price_getter():
    """Тест геттера цены"""
    product = Product("Test", "Test Description", 100, 10)
    assert product.price == 100


def test_product_price_setter_positive():
    """Тест сеттера цены с положительным значением"""
    product = Product("Test", "Test Description", 100, 10)
    product.price = 150
    assert product.price == 150


def test_product_price_setter_negative():
    """Тест сеттера цены с отрицательным значением"""
    product = Product("Test", "Test Description", 100, 10)
    product.price = -50
    assert product.price == 100  # цена не должна измениться


def test_product_price_setter_zero():
    """Тест сеттера цены с нулевым значением"""
    product = Product("Test", "Test Description", 100, 10)
    product.price = 0
    assert product.price == 100  # цена не должна измениться


def test_category_initialization():
    """Тест инициализации категории"""
    category = Category("Test Category", "Test Description")
    assert category.name == "Test Category"
    assert category.description == "Test Description"
    assert Category.total_categories > 0


def test_category_add_product():
    """Тест добавления продукта в категорию"""
    category = Category("Test Category", "Test Description")
    product = Product("Test Product", "Desc", 100, 10)

    initial_count = Category.total_unique_products
    category.add_product(product)

    assert Category.total_unique_products == initial_count + 1


def test_category_products_getter():
    """Тест геттера продуктов категории"""
    category = Category("Test Category", "Test Description")
    product = Product("Test Product", "Desc", 100, 10)
    category.add_product(product)

    products_str = category.products
    expected = "Test Product, 100 руб. Остаток: 10 шт."
    assert expected in products_str


def test_category_products_getter_multiple():
    """Тест геттера с несколькими продуктами"""
    category = Category("Test Category", "Test Description")
    product1 = Product("Product 1", "Desc", 100, 10)
    product2 = Product("Product 2", "Desc", 200, 20)

    category.add_product(product1)
    category.add_product(product2)

    products_str = category.products
    assert "Product 1, 100 руб. Остаток: 10 шт." in products_str
    assert "Product 2, 200 руб. Остаток: 20 шт." in products_str


def test_new_product_classmethod():
    """Тест класс-метода создания продукта"""
    data = {
        'name': 'New Product',
        'description': 'New Description',
        'price': 200,
        'quantity': 15
    }
    product = Product.new_product(data)

    assert product.name == 'New Product'
    assert product.description == 'New Description'
    assert product.price == 200
    assert product.quantity == 15


def test_new_product_with_check_existing():
    """Тест создания продукта с проверкой на дубликаты (существующий)"""
    existing_products = []
    product1 = Product("Same Product", "Desc", 100, 5)
    existing_products.append(product1)

    data = {
        'name': 'Same Product',
        'description': 'New Desc',
        'price': 150,
        'quantity': 3
    }

    result = Product.new_product_with_check(data, existing_products)

    # Должен вернуть существующий продукт с обновленными параметрами
    assert result is product1
    assert result.quantity == 8  # 5 + 3
    assert result.price == 150  # должна быть более высокая цена


def test_new_product_with_check_new():
    """Тест создания продукта с проверкой на дубликаты (новый)"""
    existing_products = []
    product1 = Product("Existing Product", "Desc", 100, 5)
    existing_products.append(product1)

    data = {
        'name': 'New Product',
        'description': 'New Desc',
        'price': 150,
        'quantity': 3
    }

    result = Product.new_product_with_check(data, existing_products)

    # Должен создать новый продукт
    assert result is not product1
    assert result.name == 'New Product'
    assert result.quantity == 3


def test_private_attribute_access():
    """Тест доступа к приватным атрибутам"""
    category = Category("Test", "Description")
    with pytest.raises(AttributeError):
        category.__products  # должно вызвать ошибку

    product = Product("Test", "Desc", 100, 5)
    with pytest.raises(AttributeError):
        product.__price  # должно вызвать ошибку


def test_category_total_counters():
    """Тест счетчиков категорий"""
    initial_categories = Category.total_categories
    initial_products = Category.total_unique_products

    category1 = Category("Category 1", "Desc")
    category2 = Category("Category 2", "Desc")

    product = Product("Test", "Desc", 100, 5)
    category1.add_product(product)

    assert Category.total_categories == initial_categories + 2
    assert Category.total_unique_products == initial_products + 1


if __name__ == "__main__":
    pytest.main(["-v", "--tb=line"])