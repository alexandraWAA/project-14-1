import pytest
from project.src.main import Product, Category


@pytest.fixture
def sample_product():
    """Фикстура для создания тестового продукта."""
    return Product("Телефон", "Смартфон", 30000, 5)


@pytest.fixture
def sample_product2():
    """Фикстура для создания второго тестового продукта."""
    return Product("Наушники", "Беспроводные наушники", 5000, 10)


@pytest.fixture
def sample_category(sample_product, sample_product2):
    """Фикстура для создания тестовой категории с продуктами."""
    return Category("Техника", "Разная техника", [sample_product, sample_product2])


class TestProduct:
    """Тесты для класса Product."""

    def test_product_creation(self, sample_product):
        """Тест создания продукта."""
        assert sample_product.name == "Телефон"
        assert sample_product.description == "Смартфон"
        assert sample_product.price == 30000
        assert sample_product.quantity == 5

    def test_product_str(self, sample_product):
        """Тест строкового представления продукта."""
        expected_str = "Телефон, 30000 руб. Остаток: 5 шт."
        assert str(sample_product) == expected_str

    def test_product_add(self, sample_product, sample_product2):
        """Тест сложения продуктов."""
        # 30000*5 + 5000*10 = 150000 + 50000 = 200000
        expected_sum = 30000 * 5 + 5000 * 10
        assert sample_product + sample_product2 == expected_sum

    def test_product_add_different_types(self, sample_product):
        """Тест сложения продуктов разных типов (должно вызывать ошибку)."""
        with pytest.raises(TypeError):
            sample_product + "строка"

    def test_price_setter_positive(self, sample_product):
        """Тест сеттера цены с положительным значением."""
        sample_product.price = 35000
        assert sample_product.price == 35000

    def test_price_setter_negative(self, sample_product, capsys):
        """Тест сеттера цены с отрицательным значением."""
        sample_product.price = -1000
        captured = capsys.readouterr()
        assert captured.out.strip() == "Цена не должна быть нулевая или отрицательная"
        assert sample_product.price == 30000  # Цена не должна измениться

    def test_price_setter_zero(self, sample_product, capsys):
        """Тест сеттера цены с нулевым значением."""
        sample_product.price = 0
        captured = capsys.readouterr()
        assert captured.out.strip() == "Цена не должна быть нулевая или отрицательная"
        assert sample_product.price == 30000  # Цена не должна измениться


class TestCategory:
    """Тесты для класса Category."""

    def test_category_creation(self, sample_category):
        """Тест создания категории."""
        assert sample_category.name == "Техника"
        assert sample_category.description == "Разная техника"

    def test_category_str(self, sample_category):
        """Тест строкового представления категории."""
        expected_str = "Техника, количество продуктов: 15 шт."  # 5 + 10 = 15
        assert str(sample_category) == expected_str

    def test_category_products_property(self, sample_category):
        """Тест геттера products."""
        products_str = sample_category.products
        assert "Телефон, 30000 руб. Остаток: 5 шт." in products_str
        assert "Наушники, 5000 руб. Остаток: 10 шт." in products_str

    def test_add_product(self, sample_category):
        """Тест добавления продукта в категорию."""
        new_product = Product("Планшет", "Планшет для работы", 25000, 8)
        sample_category.add_product(new_product)

        # Проверяем, что продукт добавился
        assert len(sample_category._Category__products) == 3
        assert sample_category._Category__products[-1].name == "Планшет"

        # Проверяем обновление счетчика продуктов
        new_expected_total = 15 + 8  # 15 из фикстуры + 8 из нового продукта
        assert str(sample_category) == f"Техника, количество продуктов: {new_expected_total} шт."

    def test_category_counters(self, sample_category):
        """Тест счетчиков категорий и продуктов."""
        initial_category_count = Category.category_count
        initial_product_count = Category.product_count

        # Создаем новую категорию для проверки счетчиков
        product_a = Product("A", "A", 100, 2)
        product_b = Product("B", "B", 200, 3)
        new_category = Category("Новая", "Описание", [product_a, product_b])

        assert Category.category_count == initial_category_count + 1
        assert Category.product_count == initial_product_count + 2


# Тесты для дополнительного задания (если оно реализовано)
class TestCategoryIteration:
    """Тесты для итерации по категории (дополнительное задание)."""

    def test_category_iterable(self, sample_category, sample_product, sample_product2):
        """Тест, что по категории можно итерироваться."""
        products = list(sample_category)
        assert len(products) == 2
        assert products[0].name == "Телефон"
        assert products[1].name == "Наушники"

    def test_category_iteration_multiple_times(self, sample_category):
        """Тест многократной итерации по категории."""
        first_iter = [p.name for p in sample_category]
        second_iter = [p.name for p in sample_category]
        assert first_iter == second_iter