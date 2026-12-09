# Задача 5. LeetCode 771 — Jewels and Stones (Easy)
#
# Даны две строки: jewels и stones.
# Каждый символ jewels обозначает вид драгоценного камня.
# Каждый символ stones обозначает один имеющийся камень.
# Верните количество камней из stones, которые являются драгоценными.
# Повторяющиеся камни учитываются отдельно.
# Регистр важен: символы "a" и "A" считаются разными.
#
# Пример: jewels = "aB", stones = "aaBbC" -> 3.
# Ограничения: длины строк от 1 до 50; только английские буквы.
# Все символы jewels различны.

# Напишите решение внутри функции. Используйте return, а не print().

def num_jewels_in_stones(jewels, stones):
    pass


# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert num_jewels_in_stones('aB', 'aaBbC') == 3, "Ошибка: num_jewels_in_stones('aB', 'aaBbC') -> ожидается 3"
    assert num_jewels_in_stones('aA', 'aAAbbbb') == 3, "Ошибка: num_jewels_in_stones('aA', 'aAAbbbb') -> ожидается 3"
    assert num_jewels_in_stones('z', 'ZZ') == 0, "Ошибка: num_jewels_in_stones('z', 'ZZ') -> ожидается 0"
    assert num_jewels_in_stones('a', 'aaaa') == 4, "Ошибка: num_jewels_in_stones('a', 'aaaa') -> ожидается 4"
    assert num_jewels_in_stones('abc', 'cbaabc') == 6, "Ошибка: num_jewels_in_stones('abc', 'cbaabc') -> ожидается 6"
    assert num_jewels_in_stones('A', 'aAaA') == 2, "Ошибка: num_jewels_in_stones('A', 'aAaA') -> ожидается 2"
    assert num_jewels_in_stones('x', 'y') == 0, "Ошибка: num_jewels_in_stones('x', 'y') -> ожидается 0"

    print("Все тесты пройдены!")
