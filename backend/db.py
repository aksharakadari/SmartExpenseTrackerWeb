import sqlite3

def get_connection():
    return sqlite3.connect("expenses.db")

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY,
        date TEXT,
        description TEXT,
        amount REAL,
        category TEXT
    )""")
    cursor.execute("""CREATE TABLE IF NOT EXISTS happy_moments (
        id INTEGER PRIMARY KEY,
        date TEXT,
        moment TEXT
    )""")
    conn.commit()
    conn.close()