# Задача 26. LeetCode 136 — Single Number (Easy)
# https://leetcode.com/problems/single-number/
#
# Дан непустой массив целых чисел nums.
# Каждое число встречается ровно два раза, кроме одного.
# Верните число, которое встречается один раз.
#
# Пример: single_number([2, 2, 1]) -> 1
#
# Напишите решение внутри функции. Используйте return, а не print().

def single_number(nums):
    raise NotImplementedError


# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert single_number([2, 2, 1]) == 1, "Ошибка в тесте single_number"
    assert single_number([4, 1, 2, 1, 2]) == 4, "Ошибка в тесте single_number"
    assert single_number([1]) == 1, "Ошибка в тесте single_number"
    assert single_number([-3, 5, 5]) == -3, "Ошибка в тесте single_number"
    print("Все тесты пройдены!")
