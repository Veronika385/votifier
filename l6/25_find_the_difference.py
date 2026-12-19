# Задача 25. LeetCode 389 — Find the Difference (Easy)
# https://leetcode.com/problems/find-the-difference/
#
# Дана строка s из строчных английских букв.
# Строка t получена перестановкой букв s и добавлением одной буквы.
# Верните добавленную букву.
#
# Пример: find_the_difference('abcd', 'abcde') -> 'e'
#
# Напишите решение внутри функции. Используйте return, а не print().

def find_the_difference(s, t):
    raise NotImplementedError


# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert find_the_difference('abcd', 'abcde') == 'e', "Ошибка в тесте find_the_difference"
    assert find_the_difference('', 'y') == 'y', "Ошибка в тесте find_the_difference"
    assert find_the_difference('aabb', 'ababb') == 'b', "Ошибка в тесте find_the_difference"
    assert find_the_difference('abc', 'caxb') == 'x', "Ошибка в тесте find_the_difference"
    print("Все тесты пройдены!")
