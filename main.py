# Визначення класу Teacher
class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects
        # призначені предмети
        self.assigned_subjects = set()  


def create_schedule(subjects, teachers):
    # предмети які треба покрити
    uncovered_subjects = set(subjects)  
    selected_teachers = []

    # Жадібний алгоритм
    while uncovered_subjects:
        # викладач який покриває найбільше ще не охоплених предметів
        best_teacher = None
        best_covered = set()

        for teacher in teachers:
            covered = teacher.can_teach_subjects & uncovered_subjects
            if len(covered) > len(best_covered):
                best_teacher = teacher
                best_covered = covered
            elif len(covered) == len(best_covered) and len(covered) > 0:
                # якщо кількість предметів однакова обрати молодшого
                if best_teacher and teacher.age < best_teacher.age:
                    best_teacher = teacher
                    best_covered = covered

        # немає того хто може покрити хоч один із решти предметів
        if not best_teacher:
            return None

        # призначити викладача і позначити покриті предмети
        best_teacher.assigned_subjects = best_covered
        selected_teachers.append(best_teacher)
        uncovered_subjects -= best_covered

        # видалити викладача зі списку
        teachers.remove(best_teacher)

    return selected_teachers


if __name__ == '__main__':
    # Множина предметів
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}

    # Створення списку викладачів
    teachers = [
        Teacher("Олександр", "Іваненко", 45, "o.ivanenko@example.com", {'Математика', 'Фізика'}),
        Teacher("Марія", "Петренко", 38, "m.petrenko@example.com", {'Хімія'}),
        Teacher("Сергій", "Коваленко", 50, "s.kovalenko@example.com", {'Інформатика', 'Математика'}),
        Teacher("Наталія", "Шевченко", 29, "n.shevchenko@example.com", {'Біологія', 'Хімія'}),
        Teacher("Дмитро", "Бондаренко", 35, "d.bondarenko@example.com", {'Фізика', 'Інформатика'}),
        Teacher("Олена", "Гриценко", 42, "o.grytsenko@example.com", {'Біологія'}),
    ]

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення розкладу
    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")