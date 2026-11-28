#Дан список учеников. Каждый ученик представлен словарём с именем и оценкой. 
# Напиши функцию get_excellent_students(students), 
# которая возвращает список имён учеников, получивших оценку 5.

students = [
    {"name": "Аня", "grade": 5},
    {"name": "Илья", "grade": 4},
    {"name": "Маша", "grade": 3},
    {"name": "Оля", "grade": 5}
]

def get_excellent_students(students):
    exc_st = []
    for student in students:
        if student["grade"] != 5:
            continue
        
        exc_st.append(student["name"])

    return exc_st

print(get_excellent_students(students))