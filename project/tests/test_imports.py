# import sys
# import os
# import pytest
#
# def test_imports():
#     """Тест для проверки импортов."""
#     # Получаем путь к корневой директории проекта
#     root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
#
#     # Правильный путь к src - через project/src
#     src_dir = os.path.join(root_dir, 'project', 'src')
#
#     # Добавляем путь, если его нет
#     if src_dir not in sys.path:
#         sys.path.insert(0, src_dir)
#
#     # Проверяем существование папок
#     assert os.path.exists(src_dir), f"Папка src не найдена по пути: {src_dir}"
#     assert os.path.exists(os.path.join(src_dir, 'models')), "Папка models не найдена"
#
#     # Пробуем импортировать
#     try:
#         from models.product import Product
#         from models.category import Category
#     except ImportError as e:
#         pytest.fail(f"Не удалось импортировать: {e}")
#
#     # Создаем тестовые объекты
#     product = Product("Тест", "Описание", 100, 5)
#     assert product.name == "Тест"
#     print("Все импорты работают!")