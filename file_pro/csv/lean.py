import plotly.express as px
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

df = pd.read_csv("ply.csv")

# df_sorted = df.sort_values("Goals", ascending=False)


# df_goals = df_sorted[["Name", "Goals", "Assists", "Rating"]].set_index("Name")

# fig = px.imshow(
#     df_goals,
#     title="Goals by player",
#     text_auto=True,
#     color_continuous_scale="Reds",
# )
# fig.show()

# pos_stats = df.groupby("Position").agg(
#     Total_goals = ("Goals", "sum"),
#     Total_assists = ("Assists", "sum"),
#     Players = ("Name", "count"),
#     Avg_Rating = ("Rating", "mean"),
#     Avg_Age = ("Age", "mean"),
# )



# fig = px.imshow(
#     pos_stats,
#     title="Statistics by Position",
#     text_auto=True,
#     color_continuous_scale="Blues",
# )

# pivot_table = df.pivot_table(
#     values="Name",
#     index="Club",
#     columns="Position",
#     aggfunc="count",
#     fill_value=0,
# )

# map = px.imshow(
#     pivot_table,
#     color_continuous_scale="Reds",
#     text_auto=True,
#     title="Total players"
# )


# map.show()






# print(pivot_table)

# fig = make_subplots(
#     rows=2,
#     cols=2,
#     subplot_titles=["Goals_player", "Goals by Club", "Assists by Position", "Rating by Nationality"],
# )

# sorted_players = df.sort_values("Goals", ascending=False)
# fig.add_trace(go.Bar(
#     x=sorted_players["Name"],
#     y=sorted_players["Goals"],
#     name="Goals",
# ), row=1, col=1)
# sorted_club = df.groupby("Club")["Goals"].sum().sort_values(ascending=False).reset_index()

# fig.add_trace(go.Bar(
#     x=sorted_club["Club"],
#     y=sorted_club["Goals"],
#     name="Goals",
# ), row=1, col=2)


# sorted_pos = df.groupby("Position")["Assists"].sum().sort_values(ascending=False).reset_index()
# fig.add_trace(go.Scatter(
#     x=sorted_pos["Position"],
#     y=sorted_pos["Assists"],
#     name="Assists",
#     mode="markers"
# ), row=2, col=1)

# pivot= df.pivot_table(
#      values="Name",
#      index="Club",
#      columns="Position",
#      aggfunc="count",
#      fill_value=0,
# )

# fig.add_trace(go.Heatmap(
#     z=pivot.values,
#     x=pivot.columns.tolist(),
#     y=pivot.index.tolist(),
#     colorscale="Reds",
#     text=pivot.values,
#     texttemplate="%{text}",
# ),
#   row=2,
#   col=2,            
# )
# fig.show()



club_goals_pivot_table = df.pivot_table(
    values="Goals",
    index="Club",
    columns="Position",
    aggfunc="sum",
    fill_value=0
)

club_rating_pivot_table = df.pivot_table(
    values="Rating",
    index="Club",
    columns="Position",
    aggfunc="mean",
    fill_value=0,
)

map = make_subplots(
    rows=1,
    cols=2,
    subplot_titles=["Goals per Club x Position", "Rating per Club x Position"],
)

map.add_trace(
    go.Heatmap(
        z=club_goals_pivot_table.values,
        x=club_goals_pivot_table.columns.tolist(),
        y=club_goals_pivot_table.index.tolist(),
        colorscale="Reds",
        text=club_goals_pivot_table.values,
        texttemplate="%{text}"
    ),
    row=1,
    col=1
)

map.add_trace(
    go.Heatmap(
        z=club_rating_pivot_table.values,
        x=club_rating_pivot_table.columns.tolist(),
        y=club_rating_pivot_table.index.tolist(),
        colorscale="Reds",
        text=club_rating_pivot_table.values,
        texttemplate="%{text}"
    ),
    row=1,
    col=2
)

map.show()