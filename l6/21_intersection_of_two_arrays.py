# Задача 21. LeetCode 349 — Intersection of Two Arrays (Easy)
# https://leetcode.com/problems/intersection-of-two-arrays/
#
# Даны два массива целых чисел nums1 и nums2.
# Верните числа, которые встречаются в обоих массивах.
# Каждое число должно появиться в ответе только один раз. Порядок не важен.
#
# Пример: intersection([1, 2, 2, 1], [2, 2]) -> [2]
#
# Напишите решение внутри функции. Используйте return, а не print().

def intersection(nums1, nums2) -> list:
    res = set()
    for number in nums1:
        if number in nums2:
            res.add(number)

    return list(res)


# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert sorted(intersection([1, 2, 2, 1], [2, 2])) == [2], "Ошибка в тесте intersection"
    assert sorted(intersection([4, 9, 5], [9, 4, 9, 8, 4])) == [4, 9], "Ошибка в тесте intersection"
    assert sorted(intersection([1, 2], [3, 4])) == [], "Ошибка в тесте intersection"
    assert sorted(intersection([0, 0], [0])) == [0], "Ошибка в тесте intersection"
    print("Все тесты пройдены!")
