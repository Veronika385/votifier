# Задача 28. LeetCode 448 — Find All Numbers Disappeared in an Array (Easy)
# https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/
#
# Дан массив nums длины n. Все числа находятся в диапазоне от 1 до n.
# Верните числа из диапазона 1..n, которые отсутствуют в массиве.
# Порядок чисел в ответе не важен.
#
# Пример: find_disappeared_numbers([4, 3, 2, 7, 8, 2, 3, 1]) -> [5, 6]
#
# Напишите решение внутри функции. Используйте return, а не print().

def find_disappeared_numbers(nums):
    raise NotImplementedError


# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert sorted(find_disappeared_numbers([4, 3, 2, 7, 8, 2, 3, 1])) == [5, 6], "Ошибка в тесте find_disappeared_numbers"
    assert sorted(find_disappeared_numbers([1, 1])) == [2], "Ошибка в тесте find_disappeared_numbers"
    assert sorted(find_disappeared_numbers([1, 2, 3])) == [], "Ошибка в тесте find_disappeared_numbers"
    assert sorted(find_disappeared_numbers([2, 2, 2])) == [1, 3], "Ошибка в тесте find_disappeared_numbers"
    print("Все тесты пройдены!")
