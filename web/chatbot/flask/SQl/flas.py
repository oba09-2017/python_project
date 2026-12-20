import sqlite3


from flask import Flask, jsonify, request

app = Flask(__name__)

def get_connection():
    conn = sqlite3.connect("football.db")
    conn.row_factory = sqlite3.Row
    return conn

def rows_to_dict(row):
    return dict(row) if row else None




def init_db():
    conn = get_connection()
    conn.execute("""
    CREATE TABLE IF NOT EXISTS teams (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        points INTEGER NOT NULL,
        goals INTEGER NOT NULL,
        created_at TEXT DEFAULT (datetime('now')), 
        updated_at TEXT DEFAULT (datetime('now')) 
    )
    """)

    conn.execute("""
    CREATE TABLE IF NOT EXISTS players (
        id  INTEGER  PRIMARY KEY  AUTOINCREMENT,
        name VARCHAR(50) NOT NULL,
        age INTEGER NOT NULL,
        goals INTEGER NOT NULL,
        assists INTEGER NOT NULL,
        team_id INTEGER,
        nationality TEXT,
        created_at TEXT DEFAULT (datetime('now')), 
        updated_at TEXT DEFAULT (datetime('now')),
        FOREIGN KEY (team_id) REFERENCES teams(id)
        ON DELETE SET NULL
    )
    """)
    

    # conn.execute("INSERT INTO teams (name, points, goals) VALUES (?, ?, ?)", ("Al Nassr", "90", "35"))
    # conn.execute("""
    #      INSERT INTO players (name, age, goals, assists, team_id, nationality)
    #      VALUES (?, ?, ?, ?, ?, ?)
    #  """, ("Cristano Ronaldo", 41, 979, 239, 1, "Portuguese"))

    conn.commit()
    conn.close()
    
    
init_db()
    
# ── Endpoint 1: homepage ─────────────────────────────────
@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to the Football API ⚽",
        "endpoints": ["/teams", "/players", "/top-scorer"]
    })


# ── Endpoint 2: all teams ─────────────────────────────────
@app.route("/teams")
def get_teams():
    conn = get_connection()
    result = conn.execute("SELECT * FROM teams").fetchall()
    teams = [rows_to_dict(row) for row in result]
    
    conn.close()

    return jsonify({ "teams":  teams})


# ── Endpoint 3: all players ──────────────────────────────
@app.route("/players/<string:name>")
def get_players(name):
    
    conn = get_connection()
    
    rows = conn.execute("SELECT * FROM players WHERE name LIKE ?",(f"%{name}%",)).fetchall()
    
    conn.close()
    
    players =  [rows_to_dict(row) for row in rows]
    
    return jsonify({ "players": players})


# ── Endpoint 4: top scorer only ──────────────────────────
@app.route("/players/<int:id>")
def players_id(id):
    
    conn = get_connection()
    
    player = conn.execute("SELECT * FROM players WHERE id = ?", (id,)).fetchone()
    
    conn.close()
    
    return jsonify({"players": rows_to_dict(player)})


# ── Endpoint 5: one specific team ────────────────────────
@app.route("/teams/<name>")
def get_team(name):
    
    teams = request.args.get('teams')  # Capitalize the first letter of each word
    
    conn = get_connection()
    
    team = conn.execute("SELECT * FROM teams WHERE name = ?", (name,)).fetchone()
    
    conn.close()
    
    return jsonify({"teams": rows_to_dict(team)})


if __name__ == "__main__":
    app.run(debug=True)