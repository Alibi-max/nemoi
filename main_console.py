import json
import os

# Создание файла если его нет
if not os.path.exists("notes.json"):
    with open("notes.json", "w", encoding="utf-8") as file:
        json.dump({}, file, ensure_ascii=False)

# Загрузка заметок
def load_notes():

    with open("notes.json", "r", encoding="utf-8") as file:
        notes = json.load(file)

    return notes

# Сохранение заметок
def save_notes(notes):

    with open("notes.json", "w", encoding="utf-8") as file:
        json.dump(
            notes,
            file,
            ensure_ascii=False,
            indent=4
        )

# Показ заметок
def show_notes():

    notes = load_notes()

    if len(notes) == 0:
        print("Заметок нет")
    else:
        print("\nСписок заметок:")

        for note in notes:
            print("-", note)

# Создание заметки
def add_note():

    notes = load_notes()

    title = input("Название заметки: ")

    if title == "":
        print("Название пустое")
        return

    if title in notes:
        print("Такая заметка уже существует")
        return

    text = input("Текст заметки: ")

    notes[title] = text

    save_notes(notes)

    print("Заметка создана")

# Изменение заметки
def edit_note():

    notes = load_notes()

    title = input("Какую заметку изменить: ")

    if title not in notes:
        print("Заметка не найдена")
        return

    text = input("Новый текст: ")

    notes[title] = text

    save_notes(notes)

    print("Заметка изменена")

# Удаление заметки
def delete_note():

    notes = load_notes()

    title = input("Какую заметку удалить: ")

    if title not in notes:
        print("Заметка не найдена")
        return

    del notes[title]

    save_notes(notes)

    print("Заметка удалена")

# Главный цикл
while True:

    print("\nВыберите действие:")
    print("1 - Список заметок")
    print("2 - Создать заметку")
    print("3 - Изменить заметку")
    print("4 - Удалить заметку")
    print("5 - Выход")

    choice = input("Ваш выбор: ")

    if choice == "1":
        show_notes()

    elif choice == "2":
        add_note()

    elif choice == "3":
        edit_note()

    elif choice == "4":
        delete_note()

    elif choice == "5":
        print("Выход...")
        break

    else:
        print("Неверный выбор")