# Задача 1. LeetCode 2413 — Smallest Even Multiple (Easy)
#
# Дано положительное целое число n.
# Верните наименьшее положительное целое число, которое
# делится без остатка и на 2, и на n.
#
# Пример: n = 7 -> 14; n = 6 -> 6.
# Ограничения: 1 <= n <= 150.

# Напишите решение внутри функции. Используйте return, а не print().

def smallest_even_multiple(n):
    if n % 2 == 0:
        return n

    return n * 2

    


# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert smallest_even_multiple(7) == 14, 'Ошибка: smallest_even_multiple(7) -> ожидается 14'
    assert smallest_even_multiple(6) == 6, 'Ошибка: smallest_even_multiple(6) -> ожидается 6'
    assert smallest_even_multiple(1) == 2, 'Ошибка: smallest_even_multiple(1) -> ожидается 2'
    assert smallest_even_multiple(2) == 2, 'Ошибка: smallest_even_multiple(2) -> ожидается 2'
    assert smallest_even_multiple(15) == 30, 'Ошибка: smallest_even_multiple(15) -> ожидается 30'
    assert smallest_even_multiple(149) == 298, 'Ошибка: smallest_even_multiple(149) -> ожидается 298'
    assert smallest_even_multiple(150) == 150, 'Ошибка: smallest_even_multiple(150) -> ожидается 150'

    print("Все тесты пройдены!")
