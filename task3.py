def select_orders(codes):
    cleaned = [c.strip().upper() for c in codes]#убираем пробелы по краям и переводим в верхний регистр
    v = filter(lambda x: len(x) == 8 and x.startswith("ORD-") and x[4:].isdigit(), cleaned)#отбираем коды формата ORD- и 4 цифры
    return list(v)#превращаем результат работы filter в обычный список
def main():
    tests = [[" ord-0123 ", "ORD-77", "abc-1234", "Ord-9981", "ORD-12A4"],[]]
    for t in tests:
        print(select_orders(t))#выводим отфильтрованный список для каждого теста
if __name__ == "__main__":
    main()
