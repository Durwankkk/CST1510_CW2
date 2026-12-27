from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.users import register_user, login_user, get_user
from app_model.records import add_record, update_record, delete_record, count_records, get_all_records


def make_records_db(tmp_path):
    conn = connect_database(tmp_path / "test.db")
    conn.execute("CREATE TABLE records (mag REAL, place TEXT, time INTEGER)")
    add_record(conn, {"mag": 4.5, "place": "Dubai", "time": 1000})
    add_record(conn, {"mag": 3.0, "place": "Ajman", "time": 2000})
    return conn


def test_add_record_increases_count(tmp_path):
    conn = make_records_db(tmp_path)

    add_record(conn, {"mag": 5.0, "place": "Sharjah", "time": 3000})

    assert count_records(conn) == 3
    conn.close()


def test_update_record_changes_value(tmp_path):
    conn = make_records_db(tmp_path)

    update_record(conn, 1, "place", "Sharjah")

    assert list(get_all_records(conn)["place"]) == ["Sharjah", "Ajman"]
    conn.close()


def test_delete_record_removes_row(tmp_path):
    conn = make_records_db(tmp_path)

    delete_record(conn, 1)

    assert list(get_all_records(conn)["place"]) == ["Ajman"]
    conn.close()


def test_sql_injection_blocked(tmp_path):
    conn = connect_database(tmp_path / "test.db")
    create_user_table(conn)
    register_user(conn, "alice", "password123")

    ok, message = login_user(conn, "' OR '1'='1", "anything")

    assert ok is False
    assert get_user(conn, "' OR '1'='1") is None
    conn.close()
