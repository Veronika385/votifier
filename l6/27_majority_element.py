# Задача 27. LeetCode 169 — Majority Element (Easy)
# https://leetcode.com/problems/majority-element/
#
# Дан массив целых чисел nums.
# Одно число встречается больше чем в половине элементов массива.
# Такое число гарантированно существует. Верните его.
#
# Пример: majority_element([3, 2, 3]) -> 3
#
# Напишите решение внутри функции. Используйте return, а не print().

def majority_element(nums):
    raise NotImplementedError


# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert majority_element([3, 2, 3]) == 3, "Ошибка в тесте majority_element"
    assert majority_element([2, 2, 1, 1, 1, 2, 2]) == 2, "Ошибка в тесте majority_element"
    assert majority_element([7]) == 7, "Ошибка в тесте majority_element"
    assert majority_element([-1, -1, 2]) == -1, "Ошибка в тесте majority_element"
    print("Все тесты пройдены!")
