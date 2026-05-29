from db import get_connection

def add_happy_moment(date, moment):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO happy_moments (date, moment) VALUES (?, ?)", (date, moment))
    conn.commit()
    conn.close()

def get_happy_moments():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM happy_moments")
    rows = cursor.fetchall()
    conn.close()
    return rows