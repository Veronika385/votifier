# Задача 23. LeetCode 383 — Ransom Note (Easy)
# https://leetcode.com/problems/ransom-note/
#
# Даны строки ransom_note и magazine из строчных английских букв.
# Проверьте, можно ли составить ransom_note из букв magazine.
# Каждую букву magazine можно использовать только один раз.
#
# Пример: can_construct('a', 'b') -> False
#
# Напишите решение внутри функции. Используйте return, а не print().

def can_construct(ransom_note, magazine):
    raise NotImplementedError


# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert can_construct('a', 'b') == False, "Ошибка в тесте can_construct"
    assert can_construct('aa', 'ab') == False, "Ошибка в тесте can_construct"
    assert can_construct('aa', 'aab') == True, "Ошибка в тесте can_construct"
    assert can_construct('abc', 'cbab') == True, "Ошибка в тесте can_construct"
    print("Все тесты пройдены!")
