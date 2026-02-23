class ProductMixin:
    """
    Миксин для логирования создания объектов.
    При инициализации объекта выводит информацию о создаваемом экземпляре.
    """

    def __init__(self, *args, **kwargs):
        """
        Расширенный конструктор с логированием.
        Выводит информацию о создаваемом объекте.
        """
        # Вызываем конструктор родительского класса
        super().__init__(*args, **kwargs)

        # Формируем строку с параметрами для логирования
        params = ', '.join([repr(arg) for arg in args] +
                           [f"{k}={repr(v)}" for k, v in kwargs.items()])

        # Выводим информацию о создании объекта
        print(f"Создан объект {self.__class__.__name__}({params})")

    def __repr__(self) -> str:
        """
        Магический метод для отображения информации об объекте.
        """
        attrs = []
        # Собираем все публичные атрибуты объекта
        for key, value in self.__dict__.items():
            if not key.startswith('_'):  # Пропускаем приватные атрибуты
                attrs.append(f"{key}={repr(value)}")

        return f"{self.__class__.__name__}({', '.join(attrs)})"