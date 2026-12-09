# Задача 9. LeetCode 1221 — Split a String in Balanced Strings (Easy)
#
# Дана строка s, состоящая только из символов L и R.
# Строка называется сбалансированной, если в ней поровну L и R.
# Исходная строка гарантированно сбалансирована.
# Разбейте её на непустые последовательные сбалансированные части.
# Нельзя менять порядок символов или пропускать символы.
# Верните максимальное возможное количество таких частей.
#
# Пример: s = "RLRRLL" -> 2 ("RL" и "RRLL").
# Ограничения: длина строки от 2 до 1000.

# Напишите решение внутри функции. Используйте return, а не print().

def balanced_string_split(s):
    pass


# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert balanced_string_split('RLRRLL') == 2, "Ошибка: balanced_string_split('RLRRLL') -> ожидается 2"
    assert balanced_string_split('RL') == 1, "Ошибка: balanced_string_split('RL') -> ожидается 1"
    assert balanced_string_split('LRLRLR') == 3, "Ошибка: balanced_string_split('LRLRLR') -> ожидается 3"
    assert balanced_string_split('LLLLRRRR') == 1, "Ошибка: balanced_string_split('LLLLRRRR') -> ожидается 1"
    assert balanced_string_split('RLRRLLRLRL') == 4, "Ошибка: balanced_string_split('RLRRLLRLRL') -> ожидается 4"
    assert balanced_string_split('RLRRRLLRLL') == 2, "Ошибка: balanced_string_split('RLRRRLLRLL') -> ожидается 2"
    assert balanced_string_split('LLRRRRLL') == 2, "Ошибка: balanced_string_split('LLRRRRLL') -> ожидается 2"

    print("Все тесты пройдены!")
