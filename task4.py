def make_rating(students):
    return sorted(students, key=lambda x: (-x[1], x[0].lower()))#сортируем по баллам вниз и по имени без учёта регистра вверх
def main():
    students = [("Борис", 80), ("анна", 95), ("Вера", 80), ("Глеб", 95)]
    print(make_rating(students))#выводим итоговый рейтинг
    print(students)#проверяем, что исходный список не изменился
    print(make_rating([]))#проверяем работу на пустом списке
if __name__ == "__main__":
    main()
