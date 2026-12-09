# Задача 10. LeetCode 2315 — Count Asterisks (Easy)
#
# Дана строка s из строчных английских букв, звёздочек *
# и вертикальных черт |. Вертикальных черт всегда чётное количество.
# Первая черта образует пару со второй, третья — с четвёртой и т. д.
# Посчитайте звёздочки, которые не находятся внутри ни одной пары.
# Верните количество таких звёздочек.
#
# Пример: s = "a*|b**|c*" -> 2.
# Ограничения: длина строки от 1 до 1000.

# Напишите решение внутри функции. Используйте return, а не print().

def count_asterisks(s):
    pass


# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert count_asterisks('a*|b**|c*') == 2, "Ошибка: count_asterisks('a*|b**|c*') -> ожидается 2"
    assert count_asterisks('abc') == 0, "Ошибка: count_asterisks('abc') -> ожидается 0"
    assert count_asterisks('***') == 3, "Ошибка: count_asterisks('***') -> ожидается 3"
    assert count_asterisks('|***|') == 0, "Ошибка: count_asterisks('|***|') -> ожидается 0"
    assert count_asterisks('*|*|**|**|*') == 4, "Ошибка: count_asterisks('*|*|**|**|*') -> ожидается 4"
    assert count_asterisks('||*||') == 1, "Ошибка: count_asterisks('||*||') -> ожидается 1"
    assert count_asterisks('l|*e*et|c**o|*de|') == 2, "Ошибка: count_asterisks('l|*e*et|c**o|*de|') -> ожидается 2"
    assert count_asterisks('a|b|c') == 0, "Ошибка: count_asterisks('a|b|c') -> ожидается 0"

    print("Все тесты пройдены!")
