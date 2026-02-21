import pytest
import sys
import os

# Добавляем текущую директорию в путь для импорта
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from project.src.main import Product, Smartphone, LawnGrass, Category, Order


class TestProduct:
    """Тесты для класса Product"""

    def test_product_creation(self):
        """Тест создания продукта"""
        product = Product("Тест", "Описание", 100.0, 5)
        assert product.name == "Тест"
        assert product.description == "Описание"
        assert product.price == 100.0
        assert product.quantity == 5

    def test_price_setter_positive(self):
        """Тест установки положительной цены"""
        product = Product("Тест", "Описание", 100.0, 5)
        product.price = 150.0
        assert product.price == 150.0

    def test_price_setter_negative(self, capsys):
        """Тест установки отрицательной цены"""
        product = Product("Тест", "Описание", 100.0, 5)
        product.price = -50.0
        captured = capsys.readouterr()
        assert "Цена не должна быть нулевая или отрицательная" in captured.out
        assert product.price == 100.0

    def test_price_setter_zero(self, capsys):
        """Тест установки нулевой цены"""
        product = Product("Тест", "Описание", 100.0, 5)
        product.price = 0
        captured = capsys.readouterr()
        assert "Цена не должна быть нулевая или отрицательная" in captured.out
        assert product.price == 100.0

    def test_product_str(self):
        """Тест строкового представления продукта"""
        product = Product("Тест", "Описание", 100.0, 5)
        assert str(product) == "Тест, 100.0 руб. Остаток: 5 шт."

    def test_product_add_same_class(self):
        """Тест сложения продуктов одного класса"""
        product1 = Product("Тест1", "Описание1", 100.0, 2)
        product2 = Product("Тест2", "Описание2", 200.0, 3)
        result = product1 + product2
        assert result == (100 * 2) + (200 * 3)

    def test_product_add_different_class(self):
        """Тест сложения продуктов разных классов"""
        product = Product("Тест", "Описание", 100.0, 2)
        smartphone = Smartphone(
            "iPhone", "Смартфон Apple", 80000, 1,
            "A15 Bionic", "13 Pro", 256, "черный"
        )
        with pytest.raises(TypeError) as exc_info:
            product + smartphone
        assert "Нельзя складывать товары разных классов" in str(exc_info.value)


class TestSmartphone:
    """Тесты для класса Smartphone"""

    def test_smartphone_creation(self):
        """Тест создания смартфона"""
        smartphone = Smartphone(
            "iPhone", "Смартфон Apple", 80000, 5,
            "A15 Bionic", "13 Pro", 256, "черный"
        )
        assert smartphone.name == "iPhone"
        assert smartphone.description == "Смартфон Apple"
        assert smartphone.price == 80000
        assert smartphone.quantity == 5
        assert smartphone.efficiency == "A15 Bionic"
        assert smartphone.model == "13 Pro"
        assert smartphone.memory == 256
        assert smartphone.color == "черный"

    def test_smartphone_str(self):
        """Тест строкового представления смартфона"""
        smartphone = Smartphone(
            "iPhone", "Смартфон Apple", 80000, 5,
            "A15 Bionic", "13 Pro", 256, "черный"
        )
        # Убираем .0 из ожидаемой строки
        expected = "iPhone (13 Pro), 80000 руб. Остаток: 5 шт. Память: 256ГБ, Цвет: черный"
        assert str(smartphone) == expected

    def test_smartphone_add(self):
        """Тест сложения смартфонов"""
        smartphone1 = Smartphone(
            "iPhone", "Смартфон Apple", 80000, 2,
            "A15", "13", 128, "черный"
        )
        smartphone2 = Smartphone(
            "Samsung", "Смартфон Samsung", 70000, 3,
            "Snapdragon", "S23", 256, "белый"
        )
        result = smartphone1 + smartphone2
        assert result == (80000 * 2) + (70000 * 3)


class TestLawnGrass:
    """Тесты для класса LawnGrass"""

    def test_lawn_grass_creation(self):
        """Тест создания газонной травы"""
        grass = LawnGrass(
            "Газон", "Быстрорастущая трава", 1500, 10,
            "Россия", "7-10 дней", "зеленый"
        )
        assert grass.name == "Газон"
        assert grass.description == "Быстрорастущая трава"
        assert grass.price == 1500
        assert grass.quantity == 10
        assert grass.country == "Россия"
        assert grass.germination_period == "7-10 дней"
        assert grass.color == "зеленый"

    def test_lawn_grass_str(self):
        """Тест строкового представления газонной травы"""
        grass = LawnGrass(
            "Газон", "Быстрорастущая трава", 1500, 10,
            "Россия", "7-10 дней", "зеленый"
        )
        # Убираем .0 из ожидаемой строки
        expected = "Газон, 1500 руб. Остаток: 10 шт. Страна: Россия, Цвет: зеленый"
        assert str(grass) == expected

    def test_lawn_grass_add(self):
        """Тест сложения газонной травы"""
        grass1 = LawnGrass(
            "Газон1", "Трава1", 1000, 5,
            "Россия", "5 дней", "зеленый"
        )
        grass2 = LawnGrass(
            "Газон2", "Трава2", 2000, 3,
            "Германия", "7 дней", "темно-зеленый"
        )
        result = grass1 + grass2
        assert result == (1000 * 5) + (2000 * 3)


class TestCategory:
    """Тесты для класса Category"""

    def setup_method(self):
        """Сброс счетчиков перед каждым тестом"""
        Category.category_count = 0
        Category.product_count = 0

    def test_category_creation(self):
        """Тест создания категории"""
        category = Category("Электроника", "Электронные товары")
        assert category.name == "Электроника"
        assert category.description == "Электронные товары"
        assert category.products == []

    def test_add_product_valid(self):
        """Тест добавления валидного продукта"""
        category = Category("Электроника", "Электронные товары")
        product = Product("Тест", "Описание", 100.0, 5)
        category.add_product(product)
        assert len(category.products) == 1
        assert str(product) in category.products[0]

    def test_add_product_invalid(self):
        """Тест добавления невалидного продукта"""
        category = Category("Электроника", "Электронные товары")
        with pytest.raises(TypeError) as exc_info:
            category.add_product("Не продукт")
        assert "Можно добавлять только продукты или их наследников" in str(exc_info.value)

    def test_add_smartphone_to_category(self):
        """Тест добавления смартфона в категорию"""
        category = Category("Электроника", "Электронные товары")
        smartphone = Smartphone(
            "iPhone", "Смартфон", 80000, 1,
            "A15", "13", 256, "черный"
        )
        category.add_product(smartphone)
        assert len(category.products) == 1
        assert "iPhone" in category.products[0]

    def test_category_str(self):
        """Тест строкового представления категории"""
        product = Product("Тест", "Описание", 100.0, 5)
        category = Category("Электроника", "Электронные товары", [product])
        assert str(category) == "Электроника, количество продуктов: 5 шт."

    def test_category_with_multiple_products_str(self):
        """Тест строкового представления категории с несколькими продуктами"""
        product1 = Product("Тест1", "Описание1", 100.0, 5)
        product2 = Product("Тест2", "Описание2", 200.0, 3)
        category = Category("Электроника", "Электронные товары", [product1, product2])
        assert str(category) == "Электроника, количество продуктов: 8 шт."

    def test_category_counters(self):
        """Тест счетчиков категорий и продуктов"""
        category1 = Category("Кат1", "Описание1")
        category2 = Category("Кат2", "Описание2")

        product1 = Product("Тест1", "Описание", 100.0, 5)
        product2 = Product("Тест2", "Описание", 200.0, 3)

        category1.add_product(product1)
        category1.add_product(product2)

        assert Category.category_count == 2
        assert Category.product_count == 2

    def test_products_property_returns_strings(self):
        """Тест, что свойство products возвращает список строк"""
        product = Product("Тест", "Описание", 100.0, 5)
        category = Category("Электроника", "Электронные товары", [product])

        products = category.products
        assert isinstance(products, list)
        assert all(isinstance(p, str) for p in products)


class TestOrder:
    """Тесты для класса Order"""

    def test_order_creation(self):
        """Тест создания заказа"""
        product = Product("Тест", "Описание", 100.0, 2)
        order = Order([product])
        assert len(order.products) == 1
        assert order.products[0] == product

    def test_order_total_price(self):
        """Тест подсчета общей стоимости заказа"""
        product1 = Product("Тест1", "Описание1", 100.0, 2)
        product2 = Product("Тест2", "Описание2", 200.0, 3)
        order = Order([product1, product2])
        expected_total = (100 * 2) + (200 * 3)
        assert order.total_price() == expected_total

    def test_order_with_smartphone_total_price(self):
        """Тест подсчета стоимости заказа со смартфоном"""
        smartphone = Smartphone(
            "iPhone", "Смартфон", 80000, 2,
            "A15", "13", 256, "черный"
        )
        product = Product("Чехол", "Защитный чехол", 1000, 3)
        order = Order([smartphone, product])
        expected_total = (80000 * 2) + (1000 * 3)
        assert order.total_price() == expected_total

    def test_order_str(self):
        """Тест строкового представления заказа"""
        product = Product("Тест", "Описание", 100.0, 2)
        order = Order([product])
        order_str = str(order)
        assert "Заказ:" in order_str
        assert str(product) in order_str
        assert f"Итого: {order.total_price()} руб." in order_str

    def test_empty_order(self):
        """Тест пустого заказа"""
        order = Order([])
        assert order.total_price() == 0
        assert "Заказ:" in str(order)


if __name__ == "__main__":
    pytest.main(["-v", "--cov=main", "--cov-report=term-missing"])