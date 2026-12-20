import sqlite3

conn = sqlite3.connect('ply.db')
conn.row_factory = sqlite3.Row
cursor = conn.cursor()



cursor.execute("""
    CREATE TABLE IF NOT EXISTS players (
        id       INTEGER PRIMARY KEY AUTOINCREMENT,
        name     TEXT    NOT NULL,
        team     TEXT    NOT NULL,
        goals    INTEGER DEFAULT 0,
        assists  INTEGER DEFAULT 0
    )
""")
conn.commit()

# cursor.execute(
#     "INSERT INTO players (name, team, goals, assists) VALUES (?, ?, ?, ?)",
#     ("Cristiano Ronaldo", "Al Nassr", 980, 287)
# )
# cursor.execute(
#     "INSERT INTO players (name, team, goals, assists) VALUES (?, ?, ?, ?)",
#     ("Cole Palmer", "Chelsea", 22, 11)
# )
# conn.commit()


cursor.execute("SELECT * FROM players ORDER BY goals DESC")
players = cursor.fetchall()

for player in players:
    print(player['name'], player['team'], player['goals'], player['assists'])


cursor.execute("UPDATE players SET goals = 234 WHERE id = 2",)

conn.commit()

# Delete player
cursor.execute("DELETE FROM players WHERE id = 3"
    
)
conn.commit()

cursor.execute(
    "SELECT * FROM players WHERE id = ?",
    (1,)
)
player = cursor.fetchone()
if player:
    print(player['name'], "is on", player['team'], "with", player['goals'], "goals and", player['assists'], "assists")
conn.commit()