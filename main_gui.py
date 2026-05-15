from PyQt5.QtWidgets import(
    QApplication, QWidget,
    QLabel, QPushButton,
    QListWidget, QTextEdit,
    QHBoxLayout, QVBoxLayout,
    QInputDialog, QMessageBox
)

from note_manager import(
    load_notes,
    save_note,
    add_note,
    update_note,
    delete_note
)

app = QApplication([])

win = QWidget()
win.resize(800, 500)
win.setWindowTitle("Умные заметки")

# Элементы интерфейса
lb_notes = QLabel("Список заметок")
lw_notes = QListWidget()

lb_text = QLabel("Текст заметки")
te_text = QTextEdit()

btn_create = QPushButton("Создать")
btn_save = QPushButton("Сохранить")
btn_delete = QPushButton("Удалить")

# Layout
row = QHBoxLayout()

col1 = QVBoxLayout()
col2 = QVBoxLayout()

# Левая часть
col1.addWidget(lb_notes)
col1.addWidget(lw_notes)

# Правая часть
col2.addWidget(lb_text)
col2.addWidget(te_text)

row_buttons = QHBoxLayout()
row_buttons.addWidget(btn_create)
row_buttons.addWidget(btn_save)
row_buttons.addWidget(btn_delete)

col2.addLayout(row_buttons)

row.addLayout(col1, 30)
row.addLayout(col2, 70)

win.setLayout(row)

# Загрузка заметок
def show_notes():
    lw_notes.clear()

    notes = load_notes()

    for note in notes:
        lw_notes.addItem(note)

# Показ текста заметки
def show_note_text():
    current = lw_notes.currentItem()

    if current:
        title = current.text()

        notes = load_notes()

        te_text.setText(notes[title])

# Создание заметки
def create_note():
    title, ok = QInputDialog.getText(
        win,
        "Создание заметки",
        "Введите название:"
    )

    if ok:
        title = title.strip()

        if title == "":
            QMessageBox.warning(
                win,
                "Ошибка",
                "Название пустое"
            )
            return

        notes = load_notes()

        if title in notes:
            QMessageBox.warning(
                win,
                "Ошибка",
                "Такая заметка уже существует"
            )
            return

        add_note(title, "")

        show_notes()

# Сохранение заметки
def save_note():
    current = lw_notes.currentItem()

    if current:
        title = current.text()

        text = te_text.toPlainText()

        update_note(title, text)

        QMessageBox.information(
            win,
            "Успех",
            "Заметка сохранена"
        )

# Удаление заметки
def remove_note():
    current = lw_notes.currentItem()

    if current:
        title = current.text()

        delete_note(title)

        te_text.clear()

        show_notes()

        QMessageBox.information(
            win,
            "Успех",
            "Заметка удалена"
        )

# События
btn_create.clicked.connect(create_note)
btn_save.clicked.connect(save_note)
btn_delete.clicked.connect(remove_note)

lw_notes.currentRowChanged.connect(show_note_text)

# Запуск
show_notes()

win.show()
app.exec_()