# Задача 7. LeetCode 657 — Robot Return to Origin (Easy)
#
# Робот начинает движение из точки (0, 0).
# Строка moves содержит последовательность команд:
# U — на одну единицу вверх, D — вниз, L — влево, R — вправо.
# Выполните все команды и определите, вернётся ли робот в точку (0, 0).
# Верните True, если вернётся, иначе False.
#
# Пример: moves = "UURDDL" -> True.
# Ограничения: длина строки от 1 до 20000; только U, D, L, R.

# Напишите решение внутри функции. Используйте return, а не print().

def judge_circle(moves):
    pass


# Тесты. Не изменяйте ожидаемые результаты.
# Запустите этот файл после реализации функции.
if __name__ == "__main__":
    assert judge_circle('UURDDL') is True, "Ошибка: judge_circle('UURDDL') -> ожидается True"
    assert judge_circle('UD') is True, "Ошибка: judge_circle('UD') -> ожидается True"
    assert judge_circle('LL') is False, "Ошибка: judge_circle('LL') -> ожидается False"
    assert judge_circle('U') is False, "Ошибка: judge_circle('U') -> ожидается False"
    assert judge_circle('LRUD') is True, "Ошибка: judge_circle('LRUD') -> ожидается True"
    assert judge_circle('UUDLR') is False, "Ошибка: judge_circle('UUDLR') -> ожидается False"
    assert judge_circle('RRDLLU') is True, "Ошибка: judge_circle('RRDLLU') -> ожидается True"
    assert judge_circle('UDR') is False, "Ошибка: judge_circle('UDR') -> ожидается False"

    print("Все тесты пройдены!")
