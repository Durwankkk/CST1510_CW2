from app_model.records import add_record, delete_record, get_all_records, update_record


class RecordManager:
    """Does the record actions using one stored database connection."""

    def __init__(self, conn):
        self.conn = conn

    def get_all(self):
        return get_all_records(self.conn)

    def add(self, values):
        add_record(self.conn, values)

    def update(self, row_id, column, value):
        return update_record(self.conn, row_id, column, value)

    def delete(self, row_id):
        return delete_record(self.conn, row_id)
