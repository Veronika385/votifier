"""Демонстрация функций в Python: параметры, типы, return и вызов."""

# 1. Функция без параметров и полезного возвращаемого значения.
def say_hello() -> None:
    """Печатает приветствие."""
    print("Привет! Сегодня разбираем функции.")


say_hello()  # вызов функции


# 2. Функция с параметром.
# name: str — параметр name ожидается строковым.
# -> None — функция ничего не возвращает.
def greet(name: str) -> None:
    print(f"Добро пожаловать, {name}!")



greet("Лена")


# 3. Функция с параметрами и возвращаемым значением.
# float — число с дробной частью; -> float — тип результата.
def rectangle_area(width: float, height: float) -> float:
    area: float = width * height
    return area


room_area = rectangle_area(4.5, 3.0)
print("Площадь комнаты:", room_area)

# Значение, которое вернула функция, можно использовать дальше.
wallpaper_area: float = rectangle_area(4.5, 3.0) + 2.0
print("Площадь с запасом:", wallpaper_area)


# print показывает значение на экране.
# return передаёт значение туда, где функцию вызвали.
def make_label(item: str, quantity: int) -> str:
    label: str = f"{item}: {quantity} шт."
    return label


label_text: str = make_label("карандаши", 12)
print(label_text)


# 4. Функция получает словарь с настройками и возвращает новый словарь.
# dict[str, int] — словарь, где ключи строковые, а значения целые числа.
def add_brightness(settings: dict[str, int], amount: int) -> dict[str, int]:
    new_settings: dict[str, int] = {
        "brightness": settings["brightness"] + amount,
        "volume": settings["volume"],
    }
    return new_settings


current_settings: dict[str, int] = {"brightness": 60, "volume": 25}
updated_settings: dict[str, int] = add_brightness(current_settings, 10)
print("Исходные настройки:", current_settings)
print("Новые настройки:", updated_settings)


# Аннотации типов (например, name: str и -> float) объясняют,
# какие значения ожидаются и что функция возвращает. Python сам
# обычно не запрещает передать значение другого типа: аннотации
# помогают читать код и проверять его специальными инструментами.

# https://mastergroosha.github.io/aiogram-3-guide/