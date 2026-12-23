import sqlite3


def init_db():
    conn = sqlite3.connect('fixflow.db')
    cursor = conn.cursor()

    # 1. Issues table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS issues (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            title TEXT NOT NULL,
            question TEXT NOT NULL
        )
    ''')

    # 2. Solutions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS solutions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            issue_id INTEGER,
            step TEXT NOT NULL,
            times_worked INTEGER DEFAULT 0,
            times_failed INTEGER DEFAULT 0,
            FOREIGN KEY (issue_id) REFERENCES issues (id)
        )
    ''')

    # 3. Ticket Logs table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ticket_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            issue_title TEXT NOT NULL,
            status TEXT NOT NULL,
            notes TEXT
        )
    ''')

    conn.commit()
    conn.close()


if __name__ == '__main__':
    init_db()