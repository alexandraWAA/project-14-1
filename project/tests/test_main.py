import pytest
import sys
import os

# Добавляем путь к корневой папке проекта
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

# Импортируем из project.main
from project.main import Product, Smartphone, LawnGrass, Category, Order, ZeroQuantityError
import pytest
import sys
import os

# Добавляем путь к корневой папке проекта
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from main import (
    Product, Smartphone, LawnGrass, Category, Order,
    ZeroQuantityError  # Убрали ZeroDivisionError из импорта
)


class TestProduct:
    """Тесты для класса Product"""

    def test_product_creation_valid(self):
        """Тест создания продукта с валидными данными"""
        product = Product("Тест", "Описание", 100.0, 5)
        assert product.name == "Тест"
        assert product.description == "Описание"
        assert product.price == 100.0
        assert product.quantity == 5

    def test_product_creation_zero_quantity(self):
        """Тест создания продукта с нулевым количеством"""
        with pytest.raises(ValueError) as exc_info:
            Product("Тест", "Описание", 100.0, 0)
        assert "Товар с нулевым количеством не может быть добавлен" in str(exc_info.value)

    def test_product_creation_negative_quantity(self):
        """Тест создания продукта с отрицательным количеством"""
        with pytest.raises(ValueError) as exc_info:
            Product("Тест", "Описание", 100.0, -5)
        assert "Товар с нулевым количеством не может быть добавлен" in str(exc_info.value)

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

    def test_smartphone_creation_valid(self):
        """Тест создания смартфона с валидными данными"""
        smartphone = Smartphone(
            "iPhone", "Смартфон Apple", 80000, 5,
            "A15 Bionic", "13 Pro", 256, "черный"
        )
        assert smartphone.name == "iPhone"
        assert smartphone.efficiency == "A15 Bionic"
        assert smartphone.model == "13 Pro"
        assert smartphone.memory == 256
        assert smartphone.color == "черный"

    def test_smartphone_creation_zero_quantity(self):
        """Тест создания смартфона с нулевым количеством"""
        with pytest.raises(ValueError) as exc_info:
            Smartphone(
                "iPhone", "Смартфон Apple", 80000, 0,
                "A15 Bionic", "13 Pro", 256, "черный"
            )
        assert "Товар с нулевым количеством не может быть добавлен" in str(exc_info.value)

    def test_smartphone_str(self):
        """Тест строкового представления смартфона"""
        smartphone = Smartphone(
            "iPhone", "Смартфон Apple", 80000, 5,
            "A15 Bionic", "13 Pro", 256, "черный"
        )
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

    def test_lawn_grass_creation_valid(self):
        """Тест создания газонной травы с валидными данными"""
        grass = LawnGrass(
            "Газон", "Быстрорастущая трава", 1500, 10,
            "Россия", "7-10 дней", "зеленый"
        )
        assert grass.name == "Газон"
        assert grass.country == "Россия"
        assert grass.germination_period == "7-10 дней"
        assert grass.color == "зеленый"

    def test_lawn_grass_creation_zero_quantity(self):
        """Тест создания газонной травы с нулевым количеством"""
        with pytest.raises(ValueError) as exc_info:
            LawnGrass(
                "Газон", "Быстрорастущая трава", 1500, 0,
                "Россия", "7-10 дней", "зеленый"
            )
        assert "Товар с нулевым количеством не может быть добавлен" in str(exc_info.value)

    def test_lawn_grass_str(self):
        """Тест строкового представления газонной травы"""
        grass = LawnGrass(
            "Газон", "Быстрорастущая трава", 1500, 10,
            "Россия", "7-10 дней", "зеленый"
        )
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

    def test_add_product_zero_quantity(self):
        """Тест добавления продукта с нулевым количеством"""
        category = Category("Электроника", "Электронные товары")
        with pytest.raises(ZeroQuantityError):
            # Создаем продукт с положительным количеством, затем меняем
            product = Product("Тест", "Описание", 100.0, 1)
            product.quantity = 0
            category.add_product(product)

    def test_add_product_invalid_type(self):
        """Тест добавления невалидного продукта"""
        category = Category("Электроника", "Электронные товары")
        with pytest.raises(TypeError):
            category.add_product("Не продукт")

    def test_get_average_price_with_products(self):
        """Тест подсчета среднего ценника с товарами"""
        product1 = Product("Тест1", "Описание1", 100.0, 5)
        product2 = Product("Тест2", "Описание2", 200.0, 3)
        category = Category("Тест", "Описание", [product1, product2])
        assert category.get_average_price() == 150.0

    def test_get_average_price_empty_category(self):
        """Тест подсчета среднего ценника в пустой категории"""
        category = Category("Пусто", "Пустая категория")
        assert category.get_average_price() == 0.0

    def test_get_average_price_single_product(self):
        """Тест подсчета среднего ценника с одним товаром"""
        product = Product("Тест", "Описание", 150.0, 5)
        category = Category("Тест", "Описание", [product])
        assert category.get_average_price() == 150.0

    def test_category_str(self):
        """Тест строкового представления категории"""
        product = Product("Тест", "Описание", 100.0, 5)
        category = Category("Электроника", "Электронные товары", [product])
        assert str(category) == "Электроника, количество продуктов: 5 шт."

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


class TestOrder:
    """Тесты для класса Order"""

    def test_order_creation_valid(self):
        """Тест создания заказа с валидными товарами"""
        product = Product("Тест", "Описание", 100.0, 2)
        order = Order([product])
        assert len(order.products) == 1

    def test_order_creation_with_zero_quantity(self):
        """Тест создания заказа с товаром нулевого количества"""
        with pytest.raises(ZeroQuantityError):
            product = Product("Тест", "Описание", 100.0, 0)
            order = Order([product])

    def test_add_product_to_order_valid(self):
        """Тест добавления валидного товара в заказ"""
        order = Order()
        product = Product("Тест", "Описание", 100.0, 2)
        order.add_product(product)
        assert len(order.products) == 1

    def test_add_product_to_order_zero_quantity(self):
        """Тест добавления товара с нулевым количеством в заказ"""
        order = Order()
        with pytest.raises(ZeroQuantityError):
            product = Product("Тест", "Описание", 100.0, 0)
            order.add_product(product)

    def test_order_total_price(self):
        """Тест подсчета общей стоимости заказа"""
        product1 = Product("Тест1", "Описание1", 100.0, 2)
        product2 = Product("Тест2", "Описание2", 200.0, 3)
        order = Order([product1, product2])
        assert order.total_price() == (100 * 2) + (200 * 3)

    def test_empty_order_total_price(self):
        """Тест стоимости пустого заказа"""
        order = Order([])
        assert order.total_price() == 0

    def test_order_str(self):
        """Тест строкового представления заказа"""
        product = Product("Тест", "Описание", 100.0, 2)
        order = Order([product])
        assert "Заказ:" in str(order)
        assert str(product) in str(order)

    def test_empty_order_str(self):
        """Тест строкового представления пустого заказа"""
        order = Order([])
        assert str(order) == "Заказ пуст"


class TestZeroQuantityError:
    """Тесты для пользовательского исключения"""

    def test_exception_creation_default(self):
        """Тест создания исключения с сообщением по умолчанию"""
        with pytest.raises(ZeroQuantityError) as exc_info:
            raise ZeroQuantityError()
        assert "Товар с нулевым количеством не может быть добавлен" in str(exc_info.value)

    def test_exception_creation_custom(self):
        """Тест создания исключения с кастомным сообщением"""
        custom_message = "Свой текст ошибки"
        with pytest.raises(ZeroQuantityError) as exc_info:
            raise ZeroQuantityError(custom_message)
        assert custom_message in str(exc_info.value)

    def test_exception_inheritance(self):
        """Тест наследования исключения"""
        assert issubclass(ZeroQuantityError, Exception)


if __name__ == "__main__":
    pytest.main(["-v", "--cov=main", "--cov-report=term-missing"])