import sqlite3

conn = sqlite3.connect("logs.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS logs (
    query TEXT,
    response TEXT,
    score TEXT
)
""")

def save_to_db(query, response, score):
    cursor.execute("INSERT INTO logs VALUES (?, ?, ?)", (query, response, score))
    conn.commit()