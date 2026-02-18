# import pytest
# import sys
# import os
#
# # Добавляем все возможные пути
# root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
# src_dir = os.path.join(root_dir, 'src')
# project_dir = os.path.dirname(os.path.dirname(__file__))
#
# for path in [root_dir, src_dir, project_dir]:
#     if path not in sys.path and os.path.exists(path):
#         sys.path.insert(0, path)
#
# # Прямой импорт файлов
# import importlib.util
#
# def load_module_from_file(file_path, module_name):
#     """Загружает модуль из файла по полному пути."""
#     spec = importlib.util.spec_from_file_location(module_name, file_path)
#     module = importlib.util.module_from_spec(spec)
#     spec.loader.exec_module(module)
#     return module
#
# # Пытаемся найти файлы
# possible_paths = [
#     os.path.join(root_dir, 'src', 'models', 'product.py'),
#     os.path.join(root_dir, 'models', 'product.py'),
#     os.path.join(project_dir, 'models', 'product.py'),
#     os.path.join(root_dir, 'product.py')
# ]
#
# product_module = None
# category_module = None
#
# for path in possible_paths:
#     if os.path.exists(path):
#         print(f"Найден файл: {path}")
#         if 'product' in path:
#             product_module = load_module_from_file(path, 'product')
#         if 'category' in path:
#             category_module = load_module_from_file(path, 'category')
#
# if not product_module or not category_module:
#     pytest.fail("Не удалось найти файлы product.py и category.py")
#
# # Получаем классы
# Product = product_module.Product
# Category = category_module.Category
#
#
# def test_product_creation():
#     """Тест создания продукта."""
#     product = Product("Телефон", "Смартфон", 30000, 5)
#     assert product.name == "Телефон"
#     assert product.price == 30000
#     assert product.quantity == 5
#     print("✓ Тест product_creation пройден")
#
#
# def test_product_str():
#     """Тест строкового представления."""
#     product = Product("Телефон", "Смартфон", 30000, 5)
#     expected = "Телефон, 30000 руб. Остаток: 5 шт."
#     assert str(product) == expected
#     print("✓ Тест product_str пройден")
#
#
# def test_product_add():
#     """Тест сложения продуктов."""
#     p1 = Product("Товар1", "Описание1", 100, 10)
#     p2 = Product("Товар2", "Описание2", 200, 5)
#     expected = 100 * 10 + 200 * 5  # 1000 + 1000 = 2000
#     assert p1 + p2 == expected
#     print("✓ Тест product_add пройден")
#
#
# def test_category_creation():
#     """Тест создания категории."""
#     p1 = Product("Товар1", "Описание1", 100, 10)
#     p2 = Product("Товар2", "Описание2", 200, 5)
#     category = Category("Техника", "Описание", [p1, p2])
#     assert category.name == "Техника"
#     expected_str = "Техника, количество продуктов: 15 шт."
#     assert str(category) == expected_str
#     print("✓ Тест category_creation пройден")
#
#
# if __name__ == "__main__":
#     test_product_creation()
#     test_product_str()
#     test_product_add()
#     test_category_creation()
#     print("\nВсе тесты пройдены!")