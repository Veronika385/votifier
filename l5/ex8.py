# Задача 8. LeetCode 1832 — Check if the Sentence Is Pangram (Easy)
#
# Дана строка sentence, состоящая из строчных английских букв.
# Панграмма — строка, в которой каждая из 26 букв английского
# алфавита встречается хотя бы один раз.
# Верните True, если строка является панграммой, иначе False.
#
# Пример: "thequickbrownfoxjumpsoverthelazydog" -> True.
# Пример: "helloworld" -> False.
# Ограничения: длина строки от 1 до 1000; только буквы a–z.
# Учебное задание: используйте алфавит из модуля string.

# Напишите решение внутри функции. Используйте return, а не print().

def check_if_pangram(sentence):
    pass


# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert check_if_pangram('thequickbrownfoxjumpsoverthelazydog') is True, "Ошибка: check_if_pangram('thequickbrownfoxjumpsoverthelazydog') -> ожидается True"
    assert check_if_pangram('helloworld') is False, "Ошибка: check_if_pangram('helloworld') -> ожидается False"
    assert check_if_pangram('abcdefghijklmnopqrstuvwxyz') is True, "Ошибка: check_if_pangram('abcdefghijklmnopqrstuvwxyz') -> ожидается True"
    assert check_if_pangram('zyxwvutsrqponmlkjihgfedcba') is True, "Ошибка: check_if_pangram('zyxwvutsrqponmlkjihgfedcba') -> ожидается True"
    assert check_if_pangram('abcdefghijklmnopqrstuvwxy') is False, "Ошибка: check_if_pangram('abcdefghijklmnopqrstuvwxy') -> ожидается False"
    assert check_if_pangram('aaaaaaaaaaaaaaaaaaaaaaaaaa') is False, "Ошибка: check_if_pangram('aaaaaaaaaaaaaaaaaaaaaaaaaa') -> ожидается False"
    assert check_if_pangram('abcdefghijklmnopqrstuvwxyy') is False, "Ошибка: check_if_pangram('abcdefghijklmnopqrstuvwxyy') -> ожидается False"
    assert check_if_pangram('abcdefghijklmnopqrstuvwxyzabc') is True, "Ошибка: check_if_pangram('abcdefghijklmnopqrstuvwxyzabc') -> ожидается True"

    print("Все тесты пройдены!")
