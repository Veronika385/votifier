# Задача 24. LeetCode 387 — First Unique Character in a String (Easy)
# https://leetcode.com/problems/first-unique-character-in-a-string/
#
# Дана строка s из строчных английских букв.
# Найдите первую букву, которая встречается в строке ровно один раз.
# Верните её индекс, начиная с 0. Если такой буквы нет, верните -1.
#
# Пример: first_unique_char('leetcode') -> 0
#
# Напишите решение внутри функции. Используйте return, а не print().

def first_unique_char(s):
    raise NotImplementedError


# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert first_unique_char('leetcode') == 0, "Ошибка в тесте first_unique_char"
    assert first_unique_char('loveleetcode') == 2, "Ошибка в тесте first_unique_char"
    assert first_unique_char('aabb') == -1, "Ошибка в тесте first_unique_char"
    assert first_unique_char('a') == 0, "Ошибка в тесте first_unique_char"
    print("Все тесты пройдены!")
