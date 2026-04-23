import os
import re

def compare_files(file1_name, file2_name):
    print("\nЗадание 1")
    print("Сравнение двух файлов\n")

    try:
        with open(file1_name, 'r', encoding='utf-8') as file1, open(file2_name, 'r', encoding='utf-8') as file2:
            file1_lines = file1.readlines()
            file2_lines = file2.readlines()

        if len(file1_lines) != len(file2_lines):
            print("Файлы имеют разное количество строк.")
            print(f"Файл {file1_name} имеет {len(file1_lines)} строк.")
            print(f"Файл {file2_name} имеет {len(file2_lines)} строк.")
            return

        not_match = False
        for i, (line1, line2) in enumerate(zip(file1_lines, file2_lines), start=1):
            if line1.strip() != line2.strip():
                not_match = True
                print(f"Несовпадающие строки в строке {i}:")
                print(f"Файл {file1_name}: {line1.strip()}")
                print(f"Файл {file2_name}: {line2.strip()}")
                print()

        if not not_match:
            print("Все строки совпадают.")

    except FileNotFoundError:
        print("Один из файлов не найден. Пожалуйста, проверьте путь к файлам.")


def get_file_statistics(input_file, output_file):
    print("\nЗадание 2")
    print("Статистика по файлу\n")

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            text = f.read()

        char_count = len(text)
        line_count = len(text.splitlines())

        vowels_ru = set('аеёиоуыэюя')
        vowels_en = set('aeiouy')
        all_vowels = vowels_ru | vowels_en

        consonants_ru = set('бвгджзйклмнпрстфхцчшщъь')
        consonants_en = set('bcdfghjklmnpqrstvwxz')
        all_consonants = consonants_ru | consonants_en

        vowel_count = 0
        consonant_count = 0
        digit_count = 0

        for ch in text.lower():
            if ch in all_vowels:
                vowel_count += 1
            elif ch in all_consonants:
                consonant_count += 1
            elif ch.isdigit():
                digit_count += 1

        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"Количество символов: {char_count}\n")
            f.write(f"Количество строк: {line_count}\n")
            f.write(f"Количество гласных букв: {vowel_count}\n")
            f.write(f"Количество согласных букв: {consonant_count}\n")
            f.write(f"Количество цифр: {digit_count}\n")

        print(f"Статистика успешно сохранена в файл '{output_file}'")

    except FileNotFoundError:
        print(f"Файл '{input_file}' не найден.")
    except Exception as e:
        print(f"Произошла ошибка: {e}")

def delete_last_line(input_file, output_file):
    print("\nЗадание 3")
    print("Удаление последней строки\n")

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        if len(lines) == 0:
            print("Файл пуст. Нечего удалять.")
            return

        lines_without_last = lines[:-1]

        with open(output_file, 'w', encoding='utf-8') as f:
            f.writelines(lines_without_last)

        print(f"Последняя строка удалена. Результат в файле '{output_file}'")

    except FileNotFoundError:
        print(f"Файл '{input_file}' не найден.")
    except Exception as e:
        print(f"Произошла ошибка: {e}")

def find_longest_line(filename):
    print("\nЗадание 4")
    print("Самая длинная строка\n")

    try:
        with open(filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        if len(lines) == 0:
            print("Файл пуст.")
            return 0

        max_length = 0
        longest_line = ""

        for line in lines:
            clean_line = line.rstrip('\n')
            if len(clean_line) > max_length:
                max_length = len(clean_line)
                longest_line = clean_line

        print(f"Длина самой длинной строки: {max_length}")
        print(f"Эта строка: {longest_line}")
        return max_length

    except FileNotFoundError:
        print(f"Файл '{filename}' не найден.")
        return 0
    except Exception as e:
        print(f"Произошла ошибка: {e}")
        return 0

def count_word_occurrences(filename, word):
    print("\nЗадание 5")
    print("Подсчёт вхождений слова\n")

    try:
        with open(filename, 'r', encoding='utf-8') as f:
            text = f.read()

        pattern = r'\b' + re.escape(word) + r'\b'
        matches = re.findall(pattern, text, re.IGNORECASE)
        count = len(matches)

        print(f"Слово '{word}' встречается в файле {count} раз(а).")
        return count

    except FileNotFoundError:
        print(f"Файл '{filename}' не найден.")
        return 0
    except Exception as e:
        print(f"Произошла ошибка: {e}")
        return 0

def replace_word_in_file(filename, old_word, new_word):
    print("\nЗадание 6")
    print("Замена слова в файле\n")

    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()

        pattern = r'\b' + re.escape(old_word) + r'\b'
        new_content = re.sub(pattern, new_word, content, flags=re.IGNORECASE)

        with open(filename, 'w', encoding='utf-8') as f:
            f.write(new_content)

        print(f"Все вхождения слова '{old_word}' заменены на '{new_word}' в файле '{filename}'")

    except FileNotFoundError:
        print(f"Файл '{filename}' не найден.")
    except Exception as e:
        print(f"Произошла ошибка: {e}")

def main():
    while True:
        print("МЕНЮ ЗАДАНИЙ")
        print("1. Сравнить два файла")
        print("2. Посчитать статистику файла")
        print("3. Удалить последнюю строку")
        print("4. Найти длину самой длинной строки")
        print("5. Подсчитать вхождения слова")
        print("6. Заменить слово в файле")
        print("7. Выход")
        choice = input("Выберите пункт меню: ")

        if choice == "1":
            file1_name = input("Введите полный путь к первому файлу: ")
            file2_name = input("Введите полный путь ко второму файлу: ")

            if not os.path.exists(file1_name):
                print(f"Файл {file1_name} не найден.")
                continue
            if not os.path.exists(file2_name):
                print(f"Файл {file2_name} не найден.")
                continue

            compare_files(file1_name, file2_name)

        elif choice == "2":
            input_file = input("Введите полный путь к исходному файлу: ")
            output_file = input("Введите имя файла для сохранения статистики: ")

            if not os.path.exists(input_file):
                print(f"Файл {input_file} не найден.")
                continue

            get_file_statistics(input_file, output_file)

        elif choice == "3":
            input_file = input("Введите полный путь к исходному файлу: ")
            output_file = input("Введите имя файла для сохранения результата: ")

            if not os.path.exists(input_file):
                print(f"Файл {input_file} не найден.")
                continue

            delete_last_line(input_file, output_file)

        elif choice == "4":
            filename = input("Введите полный путь к файлу: ")

            if not os.path.exists(filename):
                print(f"Файл {filename} не найден.")
                continue

            find_longest_line(filename)

        elif choice == "5":
            filename = input("Введите полный путь к файлу: ")
            word = input("Введите слово для поиска: ")

            if not os.path.exists(filename):
                print(f"Файл {filename} не найден.")
                continue

            count_word_occurrences(filename, word)

        elif choice == "6":
            filename = input("Введите полный путь к файлу: ")
            old_word = input("Какое слово заменить? ")
            new_word = input("На какое слово заменить? ")

            if not os.path.exists(filename):
                print(f"Файл {filename} не найден.")
                continue

            replace_word_in_file(filename, old_word, new_word)

        elif choice == "7":
            print("Выход из программы. До свидания!")
            break

        else:
            print("Неправильный выбор. Пожалуйста, выберите пункт от 1 до 7.")

if __name__ == "__main__":
    main()