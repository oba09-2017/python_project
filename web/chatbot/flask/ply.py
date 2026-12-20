from flask import Flask, request, jsonify
import pandas as pd

app = Flask(__name__)

df = pd.read_csv("ply.csv")
players = df.to_dict(orient="records")

# Create clean name column for player search
df["clean_name"] = (
    df["Name"]
    .astype(str)
    .str.replace("_", " ")
    .str.replace("-", " ")
    .str.lower()
    .str.strip()
)



# Aggregate statistics by position
pos_stats = df.groupby("Position").agg(
    Position_name=("Position", "first"),
    Players=("Name", "count"),
).round(1)

# Aggregate statistics by club
club_stats = df.groupby("Club").agg(
    Club_name=("Club", "first"),
    Players=("Name", "count"),
    Club_goals=("Goals", "sum"),
    Avg_rating=("Rating", "mean"),
    Positions=("Position", "count")
).round(1)

# Get average ratings by club for endpoint
avg_ratings_by_club = df.groupby("Club").agg(
    Avg_rating=("Rating", "mean")
).round(2).to_dict(orient="index")

# Convert aggregations to dictionaries for JSON responses
teams = club_stats.to_dict(orient="records")
positions_stats = pos_stats.to_dict(orient="records")
clubs = sorted(set(player["Club"] for player in players))
positions = sorted(set(player["Position"] for player in players))


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to the Football API🥰",
        "available_endpoints": {
            "/football": "Get all players",
            "/teams": "Get team statistics",
            "/teams2": "Get list of clubs",
            "/pos": "Get position statistics",
            "/positions": "Get list of positions",
            "/positions_count": "Get player count by position",
            "/avg_ratings": "Get average ratings by club",
            "/players/<name>": "Get player by name - examples: Cristiano_Ronaldo, Mohamed_Salah, Erling_Haaland",
            "/players/<age>": "Get players by age",
            "/players/<position>": "Get count of players by position"
        }
    })


@app.route("/football")
def get_players_all():
    return jsonify({
        "football": players,  
    })

@app.route("/teams")
def get_teams():
    return jsonify({
        "teams": teams,
    })

@app.route("/teams2")
def get_teams2():
    return jsonify({
        "teams": clubs,
    })

@app.route("/pos")
def get_pos():
    return jsonify({
        "positions": positions_stats,
    })

@app.route("/positions")
def get_positions():
    return jsonify({
        "positions": positions,
    })

@app.route("/positions_count")
def get_positions_count():
    positions_counter = df["Position"].value_counts().to_dict()
    return jsonify({
        "positions_count": positions_counter
    })

@app.route("/avg_ratings")
def get_avg_ratings():
    return jsonify({
        "avg_ratings_by_club": {club: data["Avg_rating"] for club, data in avg_ratings_by_club.items()},
    })

@app.route("/players/<int:age>")
def get_players_by_age(age):
    # Convert age to integer for comparison
    players_age = []
    for player in players:
        if player["Age"] >= age:
            players_age.append(player)
    
    return jsonify({
        "players": players_age
    })

@app.route("/players/<name>")
def get_player(name):
    # Format incoming URL parameter (e.g., "Cristiano_Ronaldo" -> "cristiano ronaldo")
    target_name = name.replace("_", " ").replace("-", " ").lower().strip()

    # Query the DataFrame directly
    matched = df[df["clean_name"] == target_name]

    if not matched.empty:
        # Convert the first matching row to a Python dictionary
        player_dict = matched.drop(columns=["clean_name"]).iloc[0].to_dict()
        return jsonify({"Player": player_dict})

    # Return 404 if no player was found
    return (
        jsonify({
            "message": "Player not found",
            "searched_for": name.replace("_", " "),
            "tip": "Use underscores or hyphens for names with spaces"
        }),
        404,
    )

@app.route("/players")
def get_players_by_query():
    name = request.args.get("name", default="")
    return jsonify({
        "name": name
    })

@app.errorhandler(404)
def page_not_found(e):
    return jsonify({
        "error": "404 - Page not found",
        "message": "The endpoint you're looking for doesn't exist",
        "available_endpoints": {
            "/": "List all available endpoints",
            "/football": "All players",
            "/teams": "Team stats",
            "/players/<name>": "Get a player (e.g., /players/Cristiano_Ronaldo)"
        }
    }), 404

if __name__ == "__main__":
    app.run(debug=True)