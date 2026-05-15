#8777673584:AAGc-h3Sgrdd87H44nKIPclfeDdPsj0Zvxk

import telebot
import json
import os

TOKEN = "8777673584:AAGc-h3Sgrdd87H44nKIPclfeDdPsj0Zvxk"

bot = telebot.TeleBot(TOKEN)

# Создание файла если его нет
if not os.path.exists("notes.json"):
    with open("notes.json", "w", encoding="utf-8") as file:
        json.dump({}, file, ensure_ascii=False)

# Временное хранение состояний
user_state = {}
user_title = {}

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

# Команда start
@bot.message_handler(commands=["start"])
def start(message):

    bot.send_message(
        message.chat.id,
        "Привет!\n\n"
        "/add - создать заметку\n"
        "/notes - список заметок\n"
        "/open - открыть заметку\n"
        "/edit - изменить заметку\n"
        "/delete - удалить заметку"
    )

# Создание заметки
@bot.message_handler(commands=["add"])
def add_note(message):

    user_state[message.chat.id] = "add_title"

    bot.send_message(
        message.chat.id,
        "Введите название заметки"
    )

# Список заметок
@bot.message_handler(commands=["notes"])
def show_notes(message):

    notes = load_notes()

    if len(notes) == 0:
        bot.send_message(message.chat.id, "Заметок нет")
        return

    text = "Список заметок:\n\n"

    for note in notes:
        text += f"• {note}\n"

    bot.send_message(message.chat.id, text)

# Открытие заметки
@bot.message_handler(commands=["open"])
def open_note(message):

    user_state[message.chat.id] = "open"

    bot.send_message(
        message.chat.id,
        "Введите название заметки"
    )

# Изменение заметки
@bot.message_handler(commands=["edit"])
def edit_note(message):

    user_state[message.chat.id] = "edit_title"

    bot.send_message(
        message.chat.id,
        "Введите название заметки"
    )

# Удаление заметки
@bot.message_handler(commands=["delete"])
def delete_note(message):

    user_state[message.chat.id] = "delete"

    bot.send_message(
        message.chat.id,
        "Введите название заметки"
    )

# Обработка сообщений
@bot.message_handler(func=lambda message: True)
def handle_message(message):

    chat_id = message.chat.id

    if chat_id not in user_state:
        return

    state = user_state[chat_id]

    notes = load_notes()

    # Добавление заметки
    if state == "add_title":

        title = message.text

        if title in notes:
            bot.send_message(chat_id, "Такая заметка уже существует")
            return

        user_title[chat_id] = title
        user_state[chat_id] = "add_text"

        bot.send_message(chat_id, "Введите текст заметки")

    elif state == "add_text":

        title = user_title[chat_id]

        notes[title] = message.text

        save_notes(notes)

        bot.send_message(chat_id, "Заметка сохранена")

        user_state.pop(chat_id)

    # Открытие заметки
    elif state == "open":

        title = message.text

        if title not in notes:
            bot.send_message(chat_id, "Заметка не найдена")
            return

        bot.send_message(
            chat_id,
            f"{title}\n\n{notes[title]}"
        )

        user_state.pop(chat_id)

    # Изменение заметки
    elif state == "edit_title":

        title = message.text

        if title not in notes:
            bot.send_message(chat_id, "Заметка не найдена")
            return

        user_title[chat_id] = title
        user_state[chat_id] = "edit_text"

        bot.send_message(chat_id, "Введите новый текст")

    elif state == "edit_text":

        title = user_title[chat_id]

        notes[title] = message.text

        save_notes(notes)

        bot.send_message(chat_id, "Заметка изменена")

        user_state.pop(chat_id)

    # Удаление заметки
    elif state == "delete":

        title = message.text

        if title not in notes:
            bot.send_message(chat_id, "Заметка не найдена")
            return

        del notes[title]

        save_notes(notes)

        bot.send_message(chat_id, "Заметка удалена")

        user_state.pop(chat_id)

bot.polling()