from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.users import register_user, login_user, get_user


def make_users_db(tmp_path):
    conn = connect_database(tmp_path / "test.db")
    create_user_table(conn)
    return conn


def test_register_succeeds(tmp_path):
    conn = make_users_db(tmp_path)

    ok, message = register_user(conn, "alice", "password123")

    assert ok is True
    assert get_user(conn, "alice")[2] != "password123"
    conn.close()


def test_duplicate_username_rejected(tmp_path):
    conn = make_users_db(tmp_path)
    register_user(conn, "alice", "password123")

    ok, message = register_user(conn, "alice", "password123")

    assert ok is False
    conn.close()


def test_login_right_password(tmp_path):
    conn = make_users_db(tmp_path)
    register_user(conn, "alice", "password123")

    ok, message = login_user(conn, "alice", "password123")

    assert ok is True
    conn.close()


def test_login_wrong_password(tmp_path):
    conn = make_users_db(tmp_path)
    register_user(conn, "alice", "password123")

    ok, message = login_user(conn, "alice", "wrongpassword")

    assert ok is False
    conn.close()
