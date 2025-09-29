groupmates = [
    {
        "name": "Рамазон",
        "surname": "Розикзода",
        "exams": ["Базы данных", "Аиг", "Высшая математика"],
        "marks": [5, 5, 4]
    },
    {
        "name": "Эрнест",
        "surname": "Сиау",
        "exams": ["Базы данных", "Аиг", "Высшая математика"],
        "marks": [5, 3, 4]
    },
    {
        "name": "Ламин",
        "surname": "Боджанг",
        "exams": ["Базы данных", "Аиг", "Высшая математика"],
        "marks": [3, 4, 4]
    },
    {
        "name": "Максим",
        "surname": "Жачек",
        "exams": ["Базы данных", "Аиг", "Высшая математика"],
        "marks": [3, 4, 5]
    },
]

def filter_students_by_average(students, min_average):
    filtered = []
    for student in students:
        avg = sum(student["marks"]) / len(student["marks"])
        if avg > min_average:
            filtered.append(student)
    return filtered

def print_students(students):
    print(u"Имя".ljust(15), u"Фамилия".ljust(10), u"Экзамены".ljust(30), u"Оценки".ljust(20))
    for student in students:
        print(student["name"].ljust(15), student["surname"].ljust(10), str(student["exams"]).ljust(30), str(student["marks"]).ljust(20))

if __name__ == "__main__":
    min_avg = float(input("Введите минимальный средний балл для фильтрации: "))
    filtered_students = filter_students_by_average(groupmates, min_avg)
    print_students(filtered_students)
