import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)

def get_connection():
    conn = sqlite3.connect("football3.db")
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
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
        id INTEGER PRIMARY KEY AUTOINCREMENT,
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

    conn.commit()
    conn.close()


init_db()


# ── Homepage ─────────────────────────────────────────────
@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to the Football API ⚽",
        "endpoints": {
            "GET": ["/teams", "/teams/<name>", "/players/<int:id>", "/players/search/<name>"],
            "POST": ["/teams", "/players"],
            "PUT": ["/teams/<int:id>", "/players/<int:id>"],
            "DELETE": ["/teams/<int:id>", "/players/<int:id>"]
        }
    })


# ── Teams Endpoints ──────────────────────────────────────
@app.route("/teams", methods=["GET"])
def get_teams():
    conn = get_connection()
    result = conn.execute("SELECT * FROM teams").fetchall()
    teams = [rows_to_dict(row) for row in result]
    conn.close()
    return jsonify({"teams": teams})


@app.route("/teams/<name>", methods=["GET"])
def get_team(name):
    conn = get_connection()
    team = conn.execute("SELECT * FROM teams WHERE name = ?", (name,)).fetchone()
    conn.close()
    
    if not team:
        return jsonify({"error": "Team not found"}), 404

    return jsonify({"team": rows_to_dict(team)})


@app.route("/teams", methods=["POST"])
def create_team():
    data = request.get_json()
    if not data or not all(k in data for k in ("name", "points", "goals")):
        return jsonify({"error": "Missing required fields: name, points, goals"}), 400

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO teams (name, points, goals) VALUES (?, ?, ?)",
        (data["name"], data["points"], data["goals"])
    )
    conn.commit()
    new_id = cursor.lastrowid
    
    team = conn.execute("SELECT * FROM teams WHERE id = ?", (new_id,)).fetchone()
    conn.close()

    return jsonify({"message": "Team created successfully", "team": rows_to_dict(team)}), 201


@app.route("/teams/<int:id>", methods=["PUT"])
def update_team(id):
    data = request.get_json()
    if not data or not all(k in data for k in ("name", "points", "goals")):
        return jsonify({"error": "Missing required fields: name, points, goals"}), 400

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE teams 
        SET name = ?, points = ?, goals = ?, updated_at = datetime('now')
        WHERE id = ?
    """, (data["name"], data["points"], data["goals"], id))
    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "Team not found"}), 404

    team = conn.execute("SELECT * FROM teams WHERE id = ?", (id,)).fetchone()
    conn.close()

    return jsonify({"message": "Team updated successfully", "team": rows_to_dict(team)})


@app.route("/teams/<int:id>", methods=["DELETE"])
def delete_team(id):
    conn = get_connection()
    cursor = conn.execute("DELETE FROM teams WHERE id = ?", (id,))
    conn.commit()
    deleted_rows = cursor.rowcount
    conn.close()

    if deleted_rows == 0:
        return jsonify({"error": "Team not found"}), 404

    return jsonify({"message": "Team deleted successfully"})


# ── Players Endpoints ────────────────────────────────────
@app.route("/players/<int:id>", methods=["GET"])
def get_player_by_id(id):
    conn = get_connection()
    player = conn.execute("SELECT * FROM players WHERE id = ?", (id,)).fetchone()
    conn.close()

    if not player:
        return jsonify({"error": "Player not found"}), 404

    return jsonify({"player": rows_to_dict(player)})


@app.route("/players/search/<string:name>", methods=["GET"])
def search_players(name):
    conn = get_connection()
    rows = conn.execute("SELECT * FROM players WHERE name LIKE ?", (f"%{name}%",)).fetchall()
    conn.close()

    players = [rows_to_dict(row) for row in rows]
    return jsonify({"players": players})


@app.route("/players", methods=["POST"])
def create_player():
    data = request.get_json()
    if not data or not all(k in data for k in ("name", "age", "goals", "assists")):
        return jsonify({"error": "Missing required fields: name, age, goals, assists"}), 400

    conn = get_connection()
    try:
        cursor = conn.execute(
            "INSERT INTO players (name, age, goals, assists, team_id, nationality) VALUES (?, ?, ?, ?, ?, ?)",
            (data["name"], data["age"], data["goals"], data["assists"], data.get("team_id"), data.get("nationality"))
        )
        conn.commit()
        new_id = cursor.lastrowid
        player = conn.execute("SELECT * FROM players WHERE id = ?", (new_id,)).fetchone()
        return jsonify({"message": "Player created successfully", "player": rows_to_dict(player)}), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": "Invalid team_id: referenced team does not exist"}), 400
    finally:
        conn.close()

@app.route("/players/<int:id>", methods=["PUT"])
def update_player(id):
    data = request.get_json()
    if not data or not all(k in data for k in ("name", "age", "goals", "assists")):
        return jsonify({"error": "Missing required fields: name, age, goals, assists"}), 400

    conn = get_connection()
    cursor = conn.execute(
        """UPDATE players 
           SET name=?, age=?, goals=?, assists=?, team_id=?, nationality=?, updated_at=datetime('now') 
           WHERE id=?""",
        (data["name"], data["age"], data["goals"], data["assists"], data.get("team_id"), data.get("nationality"), id)
    )
    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "Player not found"}), 404

    row = conn.execute("SELECT * FROM players WHERE id = ?", (id,)).fetchone()
    conn.close()
    return jsonify({"message": "Player updated successfully", "player": rows_to_dict(row)})


@app.route("/players/<int:id>", methods=["DELETE"])
def delete_player(id):
    conn = get_connection()
    cursor = conn.execute("DELETE FROM players WHERE id = ?", (id,))
    conn.commit()
    deleted_rows = cursor.rowcount
    conn.close()

    if deleted_rows == 0:
        return jsonify({"error": "Player not found"}), 404

    return jsonify({"message": "Player deleted successfully"})


if __name__ == "__main__":
    app.run(debug=True)