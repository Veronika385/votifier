# Задача 2. LeetCode 2652 — Sum Multiples (Easy)
#
# Дано положительное целое число n.
# Найдите сумму всех целых чисел от 1 до n включительно,
# которые делятся без остатка на 3, 5 или 7.
# Каждое подходящее число учитывается только один раз.
#
# Пример: n = 10 -> 40 (3 + 5 + 6 + 7 + 9 + 10).
# Ограничения: 1 <= n <= 1000.

# Напишите решение внутри функции. Используйте return, а не print().

def sum_multiples(n):
    s=0
    for num in range(1, n + 1, 1):
        d3 = num % 3 == 0
        d5 = num % 5 == 0
        d7 = num % 7 == 0
        if d3 or d5 or d7:
            s=s + num

    return s



# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert sum_multiples(10) == 40, 'Ошибка: sum_multiples(10) -> ожидается 40'
    assert sum_multiples(1) == 0, 'Ошибка: sum_multiples(1) -> ожидается 0'
    assert sum_multiples(2) == 0, 'Ошибка: sum_multiples(2) -> ожидается 0'
    assert sum_multiples(3) == 3, 'Ошибка: sum_multiples(3) -> ожидается 3'
    assert sum_multiples(7) == 21, 'Ошибка: sum_multiples(7) -> ожидается 21'
    assert sum_multiples(15) == 81, 'Ошибка: sum_multiples(15) -> ожидается 81'
    assert sum_multiples(21) == 140, 'Ошибка: sum_multiples(21) -> ожидается 140'

    print("Все тесты пройдены!")
