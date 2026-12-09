# Задача 6. LeetCode 3110 — Score of a String (Easy)
#
# Дана строка s из строчных английских букв.
# Для каждой пары соседних символов найдите абсолютную разность
# их числовых кодов (ASCII). Верните сумму всех таких разностей.
# Функция ord() возвращает числовой код символа,
# а abs() возвращает абсолютное значение числа.
#
# Пример: s = "abc" -> 2, поскольку |97 - 98| + |98 - 99| = 2.
# Ограничения: длина строки от 2 до 100.

# Напишите решение внутри функции. Используйте return, а не print().

def score_of_string(s):
    pass


# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert score_of_string('abc') == 2, "Ошибка: score_of_string('abc') -> ожидается 2"
    assert score_of_string('hello') == 13, "Ошибка: score_of_string('hello') -> ожидается 13"
    assert score_of_string('aa') == 0, "Ошибка: score_of_string('aa') -> ожидается 0"
    assert score_of_string('az') == 25, "Ошибка: score_of_string('az') -> ожидается 25"
    assert score_of_string('za') == 25, "Ошибка: score_of_string('za') -> ожидается 25"
    assert score_of_string('zaza') == 75, "Ошибка: score_of_string('zaza') -> ожидается 75"
    assert score_of_string('abba') == 2, "Ошибка: score_of_string('abba') -> ожидается 2"

    print("Все тесты пройдены!")
