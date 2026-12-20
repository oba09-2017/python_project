import sqlite3

conn = sqlite3.connect("app.db")
cursor = conn.cursor()

# 1. Create table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT
    )
""")

# 2. Insert data
cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)", ("Alice", "alice@example.com"))

# --- CRITICAL STEP ---
conn.commit()  # Saves changes to disk!

conn.close()