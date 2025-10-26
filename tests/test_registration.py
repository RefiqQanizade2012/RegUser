import sqlite3
import pytest
from registration.registration import create_db, add_user, authenticate_user, display_users, DB_NAME

@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    """Каждый тест работает с собственной временной базой."""
    temp_db_file = tmp_path / "users.db"
    monkeypatch.setattr("registration.registration.DB_NAME", temp_db_file)
    create_db()
    yield
    # tmp_path автоматически очищается после теста

def test_create_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users';")
    assert cursor.fetchone() is not None
    conn.close()

def test_add_new_user():
    result = add_user("testuser", "test@example.com", "123")
    assert result == "Новый пользователь успешно добавлен."
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username='testuser';")
    assert cursor.fetchone() is not None
    conn.close()

def test_add_existing_user():
    add_user("dupe", "dupe@example.com", "111")
    result = add_user("dupe", "dupe@example.com", "222")
    assert result == "Пользователь уже существует."

def test_authenticate_user_success():
    add_user("admin", "a@b.c", "pass")
    assert authenticate_user("admin", "pass") is True

def test_authenticate_user_fail():
    add_user("user", "u@b.c", "good")
    assert authenticate_user("user", "bad") is False

def test_display_users(capsys):
    add_user("alpha", "a@x.c", "1")
    add_user("beta", "b@x.c", "2")
    users = display_users()
    assert len(users) == 2  # точно только эти 2
    captured = capsys.readouterr().out
    assert "alpha" in captured and "beta" in captured

# Возможные варианты тестов:
"""
Тест добавления пользователя с существующим логином.
Тест успешной аутентификации пользователя.
Тест аутентификации несуществующего пользователя.
Тест аутентификации пользователя с неправильным паролем.
Тест отображения списка пользователей.
"""