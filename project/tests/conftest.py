import pytest
import sys
import os

# Получаем путь к корневой директории проекта (PythonProject14.1)
root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
print(f"Root dir: {root_dir}")

# Путь к папке src (project/src)
src_dir = os.path.join(root_dir, 'project', 'src')
print(f"Src dir: {src_dir}")
print(f"Src exists: {os.path.exists(src_dir)}")

# Добавляем src в путь поиска модулей
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)
    print(f"Добавлен путь: {src_dir}")

# Теперь импортируем из models (src/models)
try:
    from models.product import Product
    from models.category import Category

    print("Импорт успешен!")
except ImportError as e:
    print(f"Ошибка импорта: {e}")

    # Пробуем альтернативный импорт с project.src
    try:
        from project.src.models.product import Product
        from project.src.models.category import Category

        print("Альтернативный импорт успешен!")
    except ImportError as e2:
        print(f"Альтернативный импорт тоже не удался: {e2}")
        raise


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