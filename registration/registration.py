import sqlite3
import os

DB_NAME = 'users.db'

def create_db():
    """Создание базы данных и таблицы пользователей."""
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                email TEXT NOT NULL,
                password TEXT NOT NULL
            )
        ''')
        conn.commit()


def add_user(username, email, password):
    """Добавление нового пользователя в базу."""
    try:
        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute('INSERT INTO users (username, email, password) VALUES (?, ?, ?)',
                           (username, email, password))
            conn.commit()
        return "Новый пользователь успешно добавлен."
    except sqlite3.IntegrityError:
        return "Пользователь уже существует."


def authenticate_user(username, password):
    """Проверка логина и пароля пользователя."""
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username=? AND password=?', (username, password))
        return cursor.fetchone() is not None


def display_users():
    """Вывод всех пользователей (логин + email)."""
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT username, email FROM users')
        users = cursor.fetchall()
        for user in users:
            print(f"Логин: {user[0]}, Электронная почта: {user[1]}")
    return users


def main():
    create_db()
    print("\n1. Авторизоваться")
    print("2. Зарегистрироваться")
    choice = input("Введите ваш выбор (1/2): ")

    if choice == '1':
        username = input("Введите логин: ")
        password = input("Введите пароль: ")
        if authenticate_user(username, password):
            print("Авторизация успешна.")
        else:
            print("Неверный логин или пароль.")
    elif choice == '2':
        username = input("Введите логин нового пользователя: ")
        email = input("Введите адрес электронной почты: ")
        password = input("Введите пароль: ")
        print(add_user(username, email, password))
    else:
        print("Неверный ввод.")

if __name__ == "__main__":
    main()

