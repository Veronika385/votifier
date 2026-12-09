# Задача 4. LeetCode 1281 — Subtract the Product and Sum of Digits of an Integer (Easy)
#
# Дано положительное целое число n.
# Вычислите произведение всех его цифр и сумму всех его цифр.
# Верните произведение минус сумму.
#
# Пример: n = 1234 -> 14, потому что
# 1 * 2 * 3 * 4 - (1 + 2 + 3 + 4) = 14.
# Ограничения: 1 <= n <= 100000.

# Напишите решение внутри функции. Используйте return, а не print().

def subtract_product_and_sum(n):
    pass


# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert subtract_product_and_sum(1234) == 14, 'Ошибка: subtract_product_and_sum(1234) -> ожидается 14'
    assert subtract_product_and_sum(234) == 15, 'Ошибка: subtract_product_and_sum(234) -> ожидается 15'
    assert subtract_product_and_sum(7) == 0, 'Ошибка: subtract_product_and_sum(7) -> ожидается 0'
    assert subtract_product_and_sum(105) == -6, 'Ошибка: subtract_product_and_sum(105) -> ожидается -6'
    assert subtract_product_and_sum(705) == -12, 'Ошибка: subtract_product_and_sum(705) -> ожидается -12'
    assert subtract_product_and_sum(111) == -2, 'Ошибка: subtract_product_and_sum(111) -> ожидается -2'
    assert subtract_product_and_sum(999) == 702, 'Ошибка: subtract_product_and_sum(999) -> ожидается 702'
    assert subtract_product_and_sum(100000) == -1, 'Ошибка: subtract_product_and_sum(100000) -> ожидается -1'

    print("Все тесты пройдены!")
