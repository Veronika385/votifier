# Задача 20. LeetCode 217 — Contains Duplicate (Easy)
# https://leetcode.com/problems/contains-duplicate/
#
# Дан массив целых чисел nums.
# Верните True, если хотя бы одно число встречается дважды или чаще.
# Если все числа различны, верните False.
#
# Пример: contains_duplicate([1, 2, 3, 1]) -> True
#
# Напишите решение внутри функции. Используйте return, а не print().

def contains_duplicate(nums):
    nums_set = set(nums)
    return len(nums) != len(nums_set)
    #     return False
    # return True



# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert contains_duplicate([1, 2, 3, 1]) == True, "Ошибка в тесте contains_duplicate"
    assert contains_duplicate([1, 2, 3, 4]) == False, "Ошибка в тесте contains_duplicate"
    assert contains_duplicate([5, 5]) == True, "Ошибка в тесте contains_duplicate"
    assert contains_duplicate([-1, 0, -1]) == True, "Ошибка в тесте contains_duplicate"
    print("Все тесты пройдены!")
