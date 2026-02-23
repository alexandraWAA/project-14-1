
"""
Модели данных для системы управления магазином.
"""

from .product import Product
from .category import Category
from .smartphone import Smartphone
from .lawn_grass import LawnGrass
from .base_product import BaseProduct
from .product_mixin import ProductMixin

__all__ = [
    'Product',
    'Category',
    'Smartphone',
    'LawnGrass',
    'BaseProduct',
    'ProductMixin',
]
