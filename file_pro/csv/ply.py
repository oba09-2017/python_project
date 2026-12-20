import pandas as pd
import math

INPUT_FILE  = "ply.csv"

df = pd.read_csv(INPUT_FILE)

print("Data: ")
print(df)

total_goals = df["Goals"].sum()    
print(f"total goals:  {total_goals}")



total_assists = df["Assists"].sum()
print(f"total assists:  {total_assists}")


average_rating = round(df["Rating"].mean(), 2)
print(f"Average rating: {average_rating}")


average_age = math.floor(df["Age"].mean())
print(f"Average Age: {average_age}")


df["Contribution"] = df["Goals"] + df["Assists"]
print(df)


max_goals_idx = df["Goals"].idxmax()
top_goals_scorer = df.loc[max_goals_idx]
print("top goal scorer")
print(top_goals_scorer)


max_assist_idx = df["Assists"].idxmax()
top_assister = df.loc[max_assist_idx]
print("top assister")
print(top_assister)


max_rating_idx = df["Rating"].idxmax()
top_rating = df.loc[max_rating_idx]
print("top rating")
print(top_rating)


max_contributions_idx = df["Contribution"].idxmax()
top_contributions = df.loc[max_contributions_idx]
print("top contribution")
print(top_contributions)

youngest = df["Age"].idxmin()
youngest_player = df.loc[youngest]
print("youngest player")
print(youngest_player)


sort = df.sort_values(by="Goals", ascending=False)
topfive = sort.head(5)
print("sorted by goals")
print(topfive)


seven_most_rated = df.sort_values(by="Rating", ascending=False)
topseven = seven_most_rated.head(7)
print("==" * 12)
print("sorted by rating")
print(topseven)
print("bhvjgbyh" * 12)

positson_stjats = df.groupby("Position")["Name"].count()
print(positson_stjats)


positson_avg_g = df.groupby("Position")["Goals"].mean().round(1).sort_values(ascending=False)
print(positson_avg_g)


positson_rating = df.groupby("Position")["Rating"].mean().round(1).sort_values(ascending=False)
print(positson_rating)


position_stats = df.groupby("Position").agg(
    Players = ("Name", "count"),
    Avg_goals = ("Goals", "mean"),
    Avg_rating = ("Rating", "mean"),
).round(1)
print(position_stats)


club_stats = df.groupby("Club").agg(
    Players = ("Name", "count"),
    Club_goals = ("Goals", "sum"),
    Avg_rating = ("Rating", "mean"),
    Total_contribution = ("Contribution", "sum")
).round(1)
print(club_stats)

# Try these yourself:
#
# ANALYSE:
#   1. Which nationality has the most players?
#   2. What is the average number of appearances?
#   3. Which position has the highest average rating?

nationality = df.groupby("Nationality")["Name"].count().sort_values(ascending=False).head(2)
print(nationality)
print()

Appearances = df["Appearances"].mean().round(1)
print(Appearances)
print()

positson_avgrating = df.groupby("Position")["Rating"].mean().round(1).sort_values(ascending=False).head(1)
print(positson_rating)

print()
print("=" * 50)
print("  SEARCHING")
print("=" * 50)

# Searching for a player by name
search_name = "mohamed"
result = df[df["Name"].str.lower().str.contains(search_name)]

print(f"\n  Search for '{search_name}':")

if result.empty:
    print("Not Found")
else:
    print(result.iloc[0])


# Search for a club
search_club = "Man Utd"
result = df[df["Club"] == search_club].sort_values("Rating", ascending=False)

print(f"\n  Search for '{search_club}':")

if result.empty:
    print("Not found")
else:
    print(result)

midfelders = df[df["Position"] == "FWD"].sort_values("Goals", ascending=False)
print("\n all forwards")
print(midfelders[["Name", "Position", "Goals", "Rating"]])


high_scoring_players = df[df["Goals"] >= 15].sort_values("Goals", ascending=False)

print(f"\n  Players with 15 or more goals:")
print(high_scoring_players[["Name", "Position", "Goals", "Rating"]])


high_rating_players = df[(df["Rating"] >= 8.5) & (df["Age"] <= 25)].sort_values("Rating", ascending=False)

print(f"\n  Players with 8.5 and 25<:")
print(high_rating_players[["Name", "Position", "Goals", "Rating"]])

high_a = df[(df["Position"] == "MID") & (df["Assists"] <= 10)].sort_values("Assists", ascending=False)
print(high_a[["Name", "Position" , "Assists", "Goals"]])