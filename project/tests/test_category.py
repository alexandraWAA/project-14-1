# """
# Тесты для класса Category.
# """
#
# import pytest
# from src.models.product import Product
# from src.models.category import Category
#
#
# class TestCategory:
#     """Тесты для класса Category."""
#
#     def test_category_initialization_success(self, sample_product: Product):
#         """Тест успешной инициализации категории."""
#         # Act
#         category = Category(
#             name="Тестовая категория",
#             description="Описание тестовой категории",
#             products=[sample_product]
#         )
#
#         # Assert
#         assert category.name == "Тестовая категория"
#         assert category.description == "Описание тестовой категории"
#         assert len(category.products) == 1
#         assert category.products[0] == sample_product
#
#     def test_category_initialization_not_list(self):
#         """Тест инициализации категории с некорректным типом products."""
#         # Act & Assert
#         with pytest.raises(TypeError, match="products должен быть списком"):
#             Category("Категория", "Описание", "не список")
#
#     def test_category_str_method(self, sample_category: Category):
#         """Тест строкового представления категории."""
#         # Act
#         result = str(sample_category)
#
#         # Assert
#         assert "Тестовая категория" in result
#         assert "количество продуктов: 1" in result
#
#     def test_category_repr_method(self, sample_category: Category):
#         """Тест официального строкового представления категории."""
#         # Act
#         result = repr(sample_category)
#
#         # Assert
#         assert "Category(" in result
#         assert "name='Тестовая категория'" in result
#         assert "product_count=1" in result
#
#     def test_category_count(self, reset_category_count):
#         """Тест подсчета количества категорий."""
#         # Arrange
#         product = Product("Товар1", "Описание1", 100, 10)
#
#         # Act
#         category1 = Category("Категория1", "Описание1", [product])
#         category2 = Category("Категория2", "Описание2", [])
#
#         # Assert
#         assert Category.category_count == 2
#
#     def test_product_count(self, reset_category_count):
#         """Тест подсчета количества продуктов."""
#         # Arrange
#         product1 = Product("Товар1", "Описание1", 100, 10)
#         product2 = Product("Товар2", "Описание2", 200, 20)
#         product3 = Product("Товар3", "Описание3", 300, 30)
#
#         # Act
#         category1 = Category("Категория1", "Описание1", [product1, product2])
#         category2 = Category("Категория2", "Описание2", [product3])
#
#         # Assert
#         assert Category.product_count == 3
#
#     def test_add_product_success(self, sample_category: Category):
#         """Тест успешного добавления товара в категорию."""
#         # Arrange
#         initial_count = len(sample_category.products)
#         initial_total = Category.product_count
#         new_product = Product("Новый товар", "Описание", 500, 3)
#
#         # Act
#         sample_category.add_product(new_product)
#
#         # Assert
#         assert len(sample_category.products) == initial_count + 1
#         assert Category.product_count == initial_total + 1
#         assert sample_category.products[-1] == new_product
#
#     def test_add_product_wrong_type(self, sample_category: Category):
#         """Тест добавления некорректного типа в категорию."""
#         # Act & Assert
#         with pytest.raises(TypeError, match="Можно добавить только объект Product"):
#             sample_category.add_product("не товар")
#
#     def test_get_total_value(self):
#         """Тест расчета общей стоимости товаров в категории."""
#         # Arrange
#         product1 = Product("Товар1", "Описание1", 1000, 2)  # 2000
#         product2 = Product("Товар2", "Описание2", 500, 4)  # 2000
#         category = Category("Категория", "Описание", [product1, product2])
#
#         # Act
#         total_value = category.get_total_value()
#
#         # Assert
#         assert total_value == 4000.0
#
#     def test_empty_category_total_value(self):
#         """Тест расчета стоимости для пустой категории."""
#         # Arrange
#         category = Category("Пустая категория", "Описание", [])
#
#         # Act
#         total_value = category.get_total_value()
#
#         # Assert
#         assert total_value == 0.0