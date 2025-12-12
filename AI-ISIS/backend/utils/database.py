import sqlite3
from datetime import datetime
import threading
import os

class Database:
    def __init__(self, path='logs/security_logs.db'):
        self.path = path
        self.lock = threading.Lock()
        os.makedirs(os.path.dirname(path) if os.path.dirname(path) else 'logs', exist_ok=True)
        self._init_db()

    def _init_db(self):
        try:
            conn = sqlite3.connect(self.path)
            conn.execute('CREATE TABLE IF NOT EXISTS logs (time TEXT, event TEXT, user TEXT, status TEXT)')
            conn.commit()
            conn.close()
        except Exception:
            pass

    def insert_log(self, event, user, status):
        try:
            with self.lock:
                conn = sqlite3.connect(self.path)
                ts = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                conn.execute('INSERT INTO logs VALUES (?, ?, ?, ?)', (ts, event, user, status))
                conn.commit()
                conn.close()
        except Exception:
            pass

    def get_logs(self):
        try:
            with self.lock:
                conn = sqlite3.connect(self.path)
                logs = conn.execute('SELECT * FROM logs ORDER BY rowid DESC').fetchall()
                conn.close()
                return logs
        except Exception:
            return []

    def clear_logs(self):
        try:
            with self.lock:
                conn = sqlite3.connect(self.path)
                conn.execute('DELETE FROM logs')
                conn.commit()
                conn.close()
        except Exception:
            pass
