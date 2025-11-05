import sqlite3

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    tech TEXT,
    telegram TEXT,
    region TEXT,
    salary TEXT,
    profession TEXT,
    contact_time TEXT,
    goal TEXT
)
""")
conn.commit()

def add_user(data):
    cursor.execute("""
    INSERT INTO users (name, age, tech, telegram, region, salary, profession, contact_time, goal)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, data)
    conn.commit()

def get_all_users():
    cursor.execute("SELECT * FROM users")
    return cursor.fetchall()
