"""
Модуль для загрузки данных из JSON-файла.
"""

import json
import logging
from typing import List, Dict, Any
from pathlib import Path

from project.src.models import Product
from project.src.models import Category

# Настройка логирования
logging.basicConfig(level=logging.INFO)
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

    categories: List[Category] = []

    for category_data in data:
        if not isinstance(category_data, dict):
            logger.warning("Пропущен некорректный элемент в JSON")
            continue

        products: List[Product] = []

        for product_data in category_data.get('products', []):
            try:
                product = Product(
                    name=str(product_data.get('name', '')),
                    description=str(product_data.get('description', '')),
                    price=float(product_data.get('price', 0.0)),
                    quantity=int(product_data.get('quantity', 0))
                )
                products.append(product)
            except (ValueError, TypeError) as e:
                logger.warning(f"Ошибка создания товара: {e}")
                continue

        try:
            category = Category(
                name=str(category_data.get('name', '')),
                description=str(category_data.get('description', '')),
                products=products
            )
            categories.append(category)
            logger.info(f"Загружена категория: {category.name} "
                        f"с {len(products)} товарами")
        except (ValueError, TypeError) as e:
            logger.warning(f"Ошибка создания категории: {e}")
            continue

    logger.info(f"Успешно загружено {len(categories)} категорий")
    return categories