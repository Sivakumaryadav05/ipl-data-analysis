import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt
import seaborn as sns

# MySQL Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ipl_analysis"
)

# Query 1: Most wins by team
df_wins = pd.read_sql("""
    SELECT winner, COUNT(*) as total_wins
    FROM matches
    WHERE winner != ''
    GROUP BY winner
    ORDER BY total_wins DESC
    LIMIT 8
""", conn)

# Query 2: Toss impact
df_toss = pd.read_sql("""
    SELECT 
        SUM(CASE WHEN toss_won = winner THEN 1 ELSE 0 END) as toss_won_match,
        COUNT(*) as total_matches
    FROM matches
""", conn)

# Query 3: Season wise matches
df_season = pd.read_sql("""
    SELECT season, COUNT(*) as total_matches
    FROM matches
    GROUP BY season
    ORDER BY season
""", conn)

# Query 4: Top Player of the Match
df_pom = pd.read_sql("""
    SELECT pom, COUNT(*) as awards
    FROM matches
    WHERE pom != ''
    GROUP BY pom
    ORDER BY awards DESC
    LIMIT 10
""", conn)

conn.close()

# Chart 1: Team Wins
plt.figure(figsize=(10, 5))
sns.barplot(data=df_wins, x='winner', y='total_wins', palette='viridis')
plt.title('IPL - Most Wins by Team (2008-2023)')
plt.xlabel('Team')
plt.ylabel('Total Wins')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('team_wins.png')
plt.show()
print("Chart 1 done!")

# Chart 2: Season wise matches
plt.figure(figsize=(10, 4))
sns.lineplot(data=df_season, x='season', y='total_matches', marker='o', color='coral')
plt.title('Matches Per Season (2008-2023)')
plt.xlabel('Season')
plt.ylabel('Total Matches')
plt.tight_layout()
plt.savefig('season_matches.png')
plt.show()
print("Chart 2 done!")

# Chart 3: Top Player of the Match
plt.figure(figsize=(10, 5))
sns.barplot(data=df_pom, x='awards', y='pom', palette='magma')
plt.title('Top 10 Player of the Match Awards')
plt.xlabel('Awards')
plt.ylabel('Player')
plt.tight_layout()
plt.savefig('top_players.png')
plt.show()
print("Chart 3 done!")

# Toss Impact print
toss_pct = round(df_toss['toss_won_match'][0] / df_toss['total_matches'][0] * 100, 2)
print(f"\nToss win  = Match win Percentage: {toss_pct}%")
print("All charts saved!")