import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

df = pd.read_csv("ply.csv")

 
fig = make_subplots(
    rows=2,
    cols=2,
    subplot_titles=["Goals_player", "Goals by Club", "Assists by Position", "Rating by Nationality"],
    specs=[
        [{"type": "xy"}, {"type": "xy"}],
        [{"type": "xy"}, {"type": "domain"}]
    ]
)

sorted_players = df.sort_values("Goals", ascending=False)
fig.add_trace(go.Bar(
    x=sorted_players["Name"],
    y=sorted_players["Goals"],
    name="Goals",
), row=1, col=1)


sorted_club = df.groupby("Club")["Goals"].sum().sort_values(ascending=False).reset_index()
fig.add_trace(go.Bar(
    x=sorted_club["Club"],
    y=sorted_club["Goals"],
    name="Goals",
), row=1, col=2)


sorted_pos = df.groupby("Position")["Assists"].sum().sort_values(ascending=False).reset_index()
fig.add_trace(go.Scatter(
    x=sorted_pos["Position"],
    y=sorted_pos["Assists"],
    name="Assists",
    mode="markers"
), row=2, col=1)


sorted_nat = df.groupby("Nationality")["Rating"].sum().sort_values(ascending=False).reset_index()
fig.add_trace(go.Pie(
    labels=sorted_nat["Nationality"],
    values=sorted_nat["Rating"],
    name="Rating",
), row=2, col=2)

fig.print_grid()
fig.show()
