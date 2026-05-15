from PyQt5.QtWidgets import(
    QApplication, QWidget,
    QPushButton, QListWidget,
    QLineEdit, QTextEdit,
    QHBoxLayout, QVBoxLayout,
    QMessageBox
)

import json
import os

# Создание файла если его нет
if not os.path.exists('notes.json'):
    with open('notes.json', 'w', encoding='utf-8') as file:
        json.dump({}, file, ensure_ascii=False)

app = QApplication([])

window = QWidget()
window.resize(700, 500)
window.setWindowTitle("Умные заметки")

# Элементы интерфейса
list_notes = QListWidget()

text_note = QTextEdit()

name_note = QLineEdit()
name_note.setPlaceholderText("Название заметки")

add_note_button = QPushButton("Создать")
del_note_button = QPushButton("Удалить")
save_note_button = QPushButton("Сохранить")

# Layout
layout_main = QHBoxLayout()

layout_left = QVBoxLayout()
layout_right = QVBoxLayout()

layout_buttons = QHBoxLayout()

layout_buttons.addWidget(add_note_button)
layout_buttons.addWidget(del_note_button)
layout_buttons.addWidget(save_note_button)

layout_left.addWidget(list_notes)

layout_right.addWidget(text_note)
layout_right.addWidget(name_note)
layout_right.addLayout(layout_buttons)

layout_main.addLayout(layout_left, 3)
layout_main.addLayout(layout_right, 7)

window.setLayout(layout_main)

# Стиль
window.setStyleSheet("""
QWidget{
    background-color: #444;
    color: white;
    font-size: 18px;
    font-family: Verdana;
}

QPushButton{
    background-color: #666;
    border: 2px solid white;
    padding: 5px;
}

QLineEdit{
    background-color: white;
    color: black;
}

QTextEdit{
    background-color: white;
    color: black;
}

QListWidget{
    background-color: white;
    color: black;
}
""")

# Загрузка заметок
def load_notes():
    with open('notes.json', 'r', encoding='utf-8') as file:
        notes = json.load(file)
    return notes

# Сохранение заметок
def save_notes(notes):
    with open('notes.json', 'w', encoding='utf-8') as file:
        json.dump(notes, file, ensure_ascii=False, indent=4)

# Показ списка заметок
def show_notes():

    list_notes.clear()

    notes = load_notes()

    for note in notes:
        list_notes.addItem(note)

# Создание заметки
def add_note():

    note = name_note.text()

    if note == "":
        QMessageBox.warning(
            window,
            "Ошибка",
            "Введите название"
        )
        return

    notes = load_notes()

    if note in notes:
        QMessageBox.warning(
            window,
            "Ошибка",
            "Заметка уже существует"
        )
        return

    notes[note] = ""

    save_notes(notes)

    show_notes()

    name_note.clear()

# Удаление заметки
def del_note():

    current = list_notes.currentItem()

    if current:

        note = current.text()

        notes = load_notes()

        del notes[note]

        save_notes(notes)

        show_notes()

        text_note.clear()

# Сохранение текста
def edit_note():

    current = list_notes.currentItem()

    if current:

        note = current.text()

        text = text_note.toPlainText()

        notes = load_notes()

        notes[note] = text

        save_notes(notes)

# Открытие заметки
def open_note():

    current = list_notes.currentItem()

    if current:

        note = current.text()

        notes = load_notes()

        text = notes[note]

        text_note.setText(text)

        name_note.setText(note)

# События
add_note_button.clicked.connect(add_note)
del_note_button.clicked.connect(del_note)
save_note_button.clicked.connect(edit_note)

list_notes.itemClicked.connect(open_note)

# Старт
show_notes()

window.show()
app.exec_()