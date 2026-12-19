# Задача 29. LeetCode 350 — Intersection of Two Arrays II (Easy)
# https://leetcode.com/problems/intersection-of-two-arrays-ii/
#
# Даны два массива целых чисел nums1 и nums2.
# Верните их общие числа с учётом повторений.
# Если число встречается два раза в одном массиве и три в другом, добавьте его два раза. Порядок не важен.
#
# Пример: intersect([1, 2, 2, 1], [2, 2]) -> [2, 2]
#
# Напишите решение внутри функции. Используйте return, а не print().

def intersect(nums1, nums2):
    raise NotImplementedError


# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert sorted(intersect([1, 2, 2, 1], [2, 2])) == [2, 2], "Ошибка в тесте intersect"
    assert sorted(intersect([4, 9, 5], [9, 4, 9, 8, 4])) == [4, 9], "Ошибка в тесте intersect"
    assert sorted(intersect([1, 1, 1], [1, 1])) == [1, 1], "Ошибка в тесте intersect"
    assert sorted(intersect([1], [2])) == [], "Ошибка в тесте intersect"
    print("Все тесты пройдены!")
