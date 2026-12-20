from flask import Flask, jsonify

app = Flask(__name__)

# ── Our data (stored in Python for now) ─────────────────
teams = [
    { "name": "Man Utd",   "points": 91, "goals": 1234 },
    { "name": "Arsenal",    "points": 89, "goals": 1123 },
    { "name": "Liverpool",  "points": 84, "goals": 1045 },
    { "name": "Aston Villa","points": 68, "goals": 1076 },
]

players = [
    { "name": "Cristiano Ronaldo", "team": "Al Nassr",  "goals": 973 },
    { "name": "Cole Palmer",    "team": "Chelsea",   "goals": 567 },
    { "name": "Obaloluwa Ajayi", "team": "Street Football", "goals": 100 },
    { "name": "Bukayo Saka",    "team": "Arsenal",   "goals": 456 },
]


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
    return jsonify({ "teams": teams })


# ── Endpoint 3: all players ──────────────────────────────
@app.route("/players")
def get_players():
    return jsonify({ "players": players })


# ── Endpoint 4: top scorer only ──────────────────────────
@app.route("/top-scorer")
def top_scorer():
    best = max(players, key=lambda p: p["goals"])
    return jsonify({ "top_scorer": best })


# ── Endpoint 5: one specific team ────────────────────────
@app.route("/teams/<name>")
def get_team(name):
    # Search the list for a matching team name
    team = next(
        (t for t in teams if t["name"].lower() == name.lower()),
        None
    )
    if team:
        return jsonify(team)
    return jsonify({ "error": "Team not found" }), 404


if __name__ == "__main__":
    app.run(debug=True)