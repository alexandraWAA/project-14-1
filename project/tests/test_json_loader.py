# # Исправим импорты в тестах
# import pytest
# import sys
# import os
# import json
# import tempfile
#
# sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
#
# from project.src.utils.json_loader import load_products_from_json, save_products_to_json
# from project.src.models.product import Product
# from project.src.models.smartphone import Smartphone
# from project.src.models.lawn_grass import LawnGrass
# from project.src.models.category import Category
#
#
# class TestJsonLoader:
#     """Тесты для функций загрузки/сохранения JSON"""
#
#     def test_load_products_from_json_valid_file(self):
#         """Тест загрузки из существующего файла с правильным форматом"""
#         # Создаем временный JSON файл со списком категорий
#         test_data = [
#             {
#                 "name": "Электроника",
#                 "description": "Электронные товары",
#                 "products": [
#                     {
#                         "name": "iPhone 14",
#                         "description": "Смартфон",
#                         "price": 90000,
#                         "quantity": 5
#                     }
#                 ]
#             }
#         ]
#
#         with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
#             json.dump(test_data, f)
#             temp_file = f.name
#
#         try:
#             categories = load_products_from_json(temp_file)
#             assert isinstance(categories, list)
#             assert len(categories) == 1
#             assert categories[0].name == "Электроника"
#         finally:
#             os.unlink(temp_file)
#
#     def test_load_products_from_json_file_not_found(self):
#         """Тест загрузки из несуществующего файла"""
#         with pytest.raises(FileNotFoundError):
#             load_products_from_json("non_existent_file.json")
#
#     def test_load_products_from_json_invalid_json(self):
#         """Тест загрузки из файла с некорректным JSON"""
#         with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
#             f.write("invalid json")
#             temp_file = f.name
#
#         try:
#             with pytest.raises(json.JSONDecodeError):
#                 load_products_from_json(temp_file)
#         finally:
#             os.unlink(temp_file)
#
#     def test_load_products_from_json_not_a_list(self):
#         """Тест загрузки из файла, где данные не являются списком"""
#         test_data = {
#             "name": "Not a list",
#             "data": "wrong format"
#         }
#
#         with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
#             json.dump(test_data, f)
#             temp_file = f.name
#
#         try:
#             with pytest.raises(ValueError, match="JSON должен содержать список категорий"):
#                 load_products_from_json(temp_file)
#         finally:
#             os.unlink(temp_file)
#
#     def test_save_products_to_json(self):
#         """Тест сохранения данных в JSON"""
#         # Создаем тестовые категории
#         product1 = Product("Телефон", "Смартфон", 50000, 10)
#         product2 = Product("Наушники", "Беспроводные", 5000, 15)
#         category = Category("Техника", "Разная техника", [product1, product2])
#
#         with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
#             temp_file = f.name
#
#         try:
#             # Сохраняем
#             result = save_products_to_json([category], temp_file)
#             assert result is True
#
#             # Проверяем, что файл существует и содержит данные
#             with open(temp_file, 'r', encoding='utf-8') as f:
#                 data = json.load(f)
#
#             assert isinstance(data, list)
#             assert len(data) == 1
#             assert data[0]['name'] == "Техника"
#             assert len(data[0]['products']) == 2
#         finally:
#             os.unlink(temp_file)
#
#     def test_save_products_to_json_with_error(self, monkeypatch):
#         """Тест ошибки при сохранении данных"""
#         def mock_open(*args, **kwargs):
#             raise PermissionError("Permission denied")
#
#         monkeypatch.setattr('builtins.open', mock_open)
#
#         category = Category("Тест", "Описание")
#
#         with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
#             temp_file = f.name
#
#         try:
#             result = save_products_to_json([category], temp_file)
#             assert result is False
#         finally:
#             # Очищаем
#             if os.path.exists(temp_file):
#                 os.unlink(temp_file)
#
#     def test_load_categories_with_smartphone(self):
#         """Тест загрузки категорий со смартфонами"""
#         test_data = [
#             {
#                 "name": "Смартфоны",
#                 "description": "Мобильные телефоны",
#                 "products": [
#                     {
#                         "name": "Samsung S23",
#                         "description": "Флагман",
#                         "price": 80000,
#                         "quantity": 3,
#                         "performance": 3.36,
#                         "model": "S23 Ultra",
#                         "memory": 512,
#                         "color": "Фиолетовый",
#                         "product_type": "smartphone"
#                     }
#                 ]
#             }
#         ]
#
#         with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
#             json.dump(test_data, f)
#             temp_file = f.name
#
#         try:
#             categories = load_products_from_json(temp_file)
#             assert len(categories) == 1
#             assert categories[0].name == "Смартфоны"
#             products = list(categories[0])
#             assert len(products) == 1
#             assert isinstance(products[0], Smartphone)
#             assert products[0].model == "S23 Ultra"
#         finally:
#             os.unlink(temp_file)
#
#     def test_load_categories_with_grass(self):
#         """Тест загрузки категорий с газонной травой"""
#         test_data = [
#             {
#                 "name": "Газоны",
#                 "description": "Трава для газонов",
#                 "products": [
#                     {
#                         "name": "Газон спортивный",
#                         "description": "Для стадионов",
#                         "price": 2500,
#                         "quantity": 30,
#                         "country": "Голландия",
#                         "germination_period": "10-12 дней",
#                         "color": "Изумрудный",
#                         "product_type": "grass"
#                     }
#                 ]
#             }
#         ]
#
#         with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
#             json.dump(test_data, f)
#             temp_file = f.name
#
#         try:
#             categories = load_products_from_json(temp_file)
#             assert len(categories) == 1
#             assert categories[0].name == "Газоны"
#             products = list(categories[0])
#             assert len(products) == 1
#             assert isinstance(products[0], LawnGrass)
#             assert products[0].country == "Голландия"
#         finally:
#             os.unlink(temp_file)
#
#     def test_load_categories_with_invalid_type(self):
#         """Тест загрузки с неверным типом продукта"""
#         test_data = [
#             {
#                 "name": "Тест",
#                 "description": "Описание",
#                 "products": [
#                     {
#                         "name": "Продукт",
#                         "description": "Описание",
#                         "price": 100,
#                         "quantity": 5,
#                         "product_type": "invalid_type"
#                     }
#                 ]
#             }
#         ]
#
#         with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
#             json.dump(test_data, f)
#             temp_file = f.name
#
#         try:
#             categories = load_products_from_json(temp_file)
#             assert len(categories) == 1
#             products = list(categories[0])
#             assert len(products) == 1
#             assert isinstance(products[0], Product)  # Должен быть обычный Product
#         finally:
#             os.unlink(temp_file)
#
#     def test_load_empty_categories(self):
#         """Тест загрузки пустого списка категорий"""
#         test_data = []
#
#         with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
#             json.dump(test_data, f)
#             temp_file = f.name
#
#         try:
#             categories = load_products_from_json(temp_file)
#             assert isinstance(categories, list)
#             assert len(categories) == 0
#         finally:
#             os.unlink(temp_file)
#
#     def test_load_category_without_products(self):
#         """Тест загрузки категории без продуктов"""
#         test_data = [
#             {
#                 "name": "Пустая категория",
#                 "description": "Нет товаров",
#                 "products": []
#             }
#         ]
#
#         with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
#             json.dump(test_data, f)
#             temp_file = f.name
#
#         try:
#             categories = load_products_from_json(temp_file)
#             assert len(categories) == 1
#             assert categories[0].name == "Пустая категория"
#             products = list(categories[0])
#             assert len(products) == 0
#         finally:
#             os.unlink(temp_file)
