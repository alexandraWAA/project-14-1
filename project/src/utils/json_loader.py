import json
import logging
from pathlib import Path
from typing import List, Dict, Any, Union

from ..models.category import Category
from ..models.product import Product
from ..models.smartphone import Smartphone
from ..models.lawn_grass import LawnGrass

logger = logging.getLogger(__name__)


def load_products_from_json(file_path: str | Path) -> List[Category]:
    """
    Загрузка данных о товарах и категориях из JSON-файла.

    Args:
        file_path: Путь к JSON-файлу

    Returns:
        Список объектов Category

    Raises:
        FileNotFoundError: Если файл не найден
        json.JSONDecodeError: Если файл содержит некорректный JSON
        ValueError: Если формат данных некорректен
    """
    file_path = Path(file_path)

    if not file_path.exists():
        error_msg = f"Файл {file_path} не найден"
        logger.error(error_msg)
        raise FileNotFoundError(error_msg)

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data: List[Dict[str, Any]] = json.load(file)
    except json.JSONDecodeError as e:
        error_msg = f"Ошибка при чтении JSON-файла {file_path}: {e}"
        logger.error(error_msg)
        raise

    if not isinstance(data, list):
        error_msg = "JSON должен содержать список категорий"
        logger.error(error_msg)
        raise ValueError(error_msg)

    categories = []
    for cat_data in data:
        category = _create_category_from_dict(cat_data)
        categories.append(category)

    return categories


def save_products_to_json(categories: List[Category], file_path: str | Path) -> bool:
    """
    Сохранение данных о товарах и категориях в JSON-файл.

    Args:
        categories: Список категорий для сохранения
        file_path: Путь к JSON-файлу

    Returns:
        True если сохранение успешно, False в случае ошибки
    """
    try:
        file_path = Path(file_path)
        data = [_category_to_dict(cat) for cat in categories]

        with open(file_path, 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

        logger.info(f"Данные успешно сохранены в {file_path}")
        return True
    except Exception as e:
        logger.error(f"Ошибка при сохранении данных в {file_path}: {e}")
        return False


def _create_category_from_dict(data: Dict[str, Any]) -> Category:
    """
    Создание категории из словаря.

    Args:
        data: Словарь с данными категории

    Returns:
        Объект Category
    """
    name = data.get('name', '')
    description = data.get('description', '')
    products_data = data.get('products', [])

    category = Category(name, description)

    for prod_data in products_data:
        product = _create_product_from_dict(prod_data)
        if product:
            category.add_product(product)

    return category


def _create_product_from_dict(data: Dict[str, Any]) -> Union[Product, Smartphone, LawnGrass, None]:
    """
    Создание продукта из словаря.

    Args:
        data: Словарь с данными продукта

    Returns:
        Объект Product, Smartphone, LawnGrass или None в случае ошибки
    """
    try:
        name = data.get('name', '')
        description = data.get('description', '')
        price = data.get('price', 0)
        quantity = data.get('quantity', 0)
        product_type = data.get('product_type', 'product')

        if product_type == 'smartphone':
            return Smartphone(
                name=name,
                description=description,
                price=price,
                quantity=quantity,
                performance=data.get('performance', 0),
                model=data.get('model', ''),
                memory=data.get('memory', 0),
                color=data.get('color', '')
            )
        elif product_type == 'grass':
            return LawnGrass(
                name=name,
                description=description,
                price=price,
                quantity=quantity,
                country=data.get('country', ''),
                germination_period=data.get('germination_period', ''),
                color=data.get('color', '')
            )
        else:
            return Product(
                name=name,
                description=description,
                price=price,
                quantity=quantity
            )
    except Exception as e:
        logger.error(f"Ошибка при создании продукта из словаря: {e}")
        return None


def _category_to_dict(category: Category) -> Dict[str, Any]:
    """
    Преобразование категории в словарь для JSON.

    Args:
        category: Объект Category

    Returns:
        Словарь с данными категории
    """
    products_data = []
    for product in list(category):  # Используем итератор
        prod_dict = {
            'name': product.name,
            'description': product.description,
            'price': product.price,
            'quantity': product.quantity
        }

        if isinstance(product, Smartphone):
            prod_dict.update({
                'product_type': 'smartphone',
                'performance': product.performance,
                'model': product.model,
                'memory': product.memory,
                'color': product.color
            })
        elif isinstance(product, LawnGrass):
            prod_dict.update({
                'product_type': 'grass',
                'country': product.country,
                'germination_period': product.germination_period,
                'color': product.color
            })
        else:
            prod_dict['product_type'] = 'product'

        products_data.append(prod_dict)

    return {
        'name': category.name,
        'description': category.description,
        'products': products_data
    }
