# from l4.materials import numbers 

numbers = [2, 8, 5, 10, 3]

# Дан список чисел и число-порог. 
# Напиши функцию 
# которая возвращает сумму чисел из списка, строго больших порога.

def sum_above(lim: int, numbers: list[int]) -> int:
    """ Возвращает сумму чисел из списка numbers, строго больших порога lim. """
    s=0
    for number in numbers:
        if number > lim:
            s=s+number
    return s

print(sum_above(1, ["Один", "Семь"]))
print(sum_above(2, numbers))
print(sum_above(3, numbers))