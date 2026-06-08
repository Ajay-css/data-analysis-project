import pandas as pd
import plotly.express as px

batters = pd.read_csv("dataset/IPL2025Batters.csv")
bowlers = pd.read_csv("dataset/IPL2025Bowlers.csv")

print(batters.head())
print(batters.tail())
print(batters.shape)
print(batters.columns)

print(bowlers.head())
print(bowlers.tail())
print(bowlers.shape)
print(bowlers.columns)


# Data Cleaning

print(batters.isnull().sum()) # 0 null values in every column
print(batters.duplicated().sum()) # no duplicated values
print(bowlers.isnull().sum()) # 0 null values in every column
print(bowlers.duplicated().sum()) # no duplicated values

# TOP RUN SCORERS

top_runs = batters.nlargest(10,"Runs")

# Top batter to hix more sixes

top_sixes = batters.nlargest(10,"6s")

# Top batter to hit more boundaries

print(batters.nlargest(10,"4s"))

# More detailed Analysis

print("\nTop Strike Rate Players\n")
print(batters[batters["Runs"] > 200].sort_values("SR", ascending=False))

print("\nTop 10 players to Score more 50's\n")
print(batters.nlargest(10,"50s"))

print("\nTop 10 players to Score more 100's\n")
print(batters.nlargest(10,"100s"))

print("\nTeam Wise Total runs in season\n")
print(batters.groupby("Team")["Runs"].sum().sort_values(ascending=False))

print("\nTeam Wise Total sixes in season\n")
print(batters.groupby("Team")["6s"].sum().sort_values(ascending=False))

print("\nTop Wicket Takers\n")
print(bowlers.nlargest(10,"WKT"))

# Data Visualization for clear understanding

fig1 = px.bar(
    top_runs,
    x="Player Name",
    y="Runs",
    title="Top 10 Run Scorers"
)

fig2 = px.bar(
    top_sixes,
    x="Player Name",
    y="6s",
    title="Top 10 Six Hitters"
)

html1 = fig1.to_html(
    full_html = False,
    include_plotlyjs="cdn"
)

html2 = fig2.to_html(
    full_html=False,
    include_plotlyjs=False
)

dashboard = f"""
<html>

<head>
<title>IPL 2025 Dashboard</title>
</head>

<body>

<h1>IPL 2025 Analysis Dashboard</h1>

{html1}

{html2}

</body>

</html>
"""

with open(
    "index.html",
    "w",
    encoding="utf-8"
) as f:

    f.write(dashboard)