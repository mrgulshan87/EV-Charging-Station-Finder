import pymysql
import pymysql.cursors

class Db:
    """Wrapper matching the original project's DBConnection.Db usage:
       db.select(sql, params) -> list[dict]
       db.insert(sql, params) -> lastrowid
       db.update(sql, params) / db.delete(sql, params) -> rowcount
    """
    def __init__(self):
        self.conn = pymysql.connect(
            host="localhost",
            user="root",
            password="GN28259813",              # <-- set your MySQL password
            database="ev_charging_db",
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=False
        )

    def select(self, sql, params=None):
        with self.conn.cursor() as cur:
            cur.execute(sql, params or ())
            return cur.fetchall()

    def insert(self, sql, params=None):
        with self.conn.cursor() as cur:
            cur.execute(sql, params or ())
        self.conn.commit()
        return cur.lastrowid

    def update(self, sql, params=None):
        with self.conn.cursor() as cur:
            cur.execute(sql, params or ())
        self.conn.commit()
        return cur.rowcount

    delete = update

    def __del__(self):
        try:
            self.conn.close()
        except Exception:
            pass
