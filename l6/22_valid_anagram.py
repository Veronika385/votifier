# Задача 22. LeetCode 242 — Valid Anagram (Easy)
# https://leetcode.com/problems/valid-anagram/
#
# Даны строки s и t из строчных английских букв.
# Верните True, если t можно получить перестановкой букв s.
# Каждая буква должна встречаться одинаковое число раз.
#
# Пример: is_anagram('anagram', 'nagaram') -> True
#
# Напишите решение внутри функции. Используйте return, а не print().

def is_anagram(s, t):
    raise NotImplementedError


# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert is_anagram('anagram', 'nagaram') == True, "Ошибка в тесте is_anagram"
    assert is_anagram('rat', 'car') == False, "Ошибка в тесте is_anagram"
    assert is_anagram('aab', 'abb') == False, "Ошибка в тесте is_anagram"
    assert is_anagram('a', 'a') == True, "Ошибка в тесте is_anagram"
    print("Все тесты пройдены!")
