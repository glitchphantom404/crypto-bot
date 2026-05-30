import sqlite3

conn = sqlite3.connect("crypto_bot.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY,
    language TEXT DEFAULT 'en'
)
""")

conn.commit()

print("Database initialized.")