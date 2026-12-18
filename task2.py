def parse_item(line):
    code, sep1, rest = line.partition("|")  # отделяем код от остальной части строки
    name, sep2, qty = rest.partition("|")  # делим остаток на название и количество
    if not sep1 or not sep2:  # если хотя бы одного разделителя не было, полей меньше трёх
        return None
    code = code.strip().upper()  # чистим пробелы у кода и переводим в верхний регистр
    name = name.strip()  # убираем пробелы вокруг названия
    qty = qty.strip()  # убираем пробелы вокруг количества
    if not code or not name or not qty.isdigit():  # проверяем пустоту полей и цифры в количестве
        return None
    count = int(qty)  # переводим строку с количеством в целое число
    if count <= 0:  # количество должно быть строго больше нуля
        return None
    return (code, name, count)  # возвращаем готовый кортеж


def main():
    tests = [
        " bk-12 | Тетрадь | 4 ", " pen-1|Ручка|0", "a-3|Ластик|два", "x-2|Папка"]
    for t in tests:
        print(parse_item(t))  # выводим результат проверки каждой карточки


if __name__ == "__main__":
    main()
