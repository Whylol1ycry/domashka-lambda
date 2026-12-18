def clean_names(text):
    words = text.strip().split()#убираем пробелы по краям и режем на слова
    return ", ".join(words).title()#склеиваем через запятую и делаем с заглавной
def main():
    tests = ["  аННА    иВАН   МАРИЯ  ", " пЕТР ","     "]
    for t in tests:
        print(clean_names(t))#выводим результат для каждого теста
if __name__ == "__main__":
    main()
