import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).resolve().parent
DB = BASE / "data" / "github_projects.db"
OUT = BASE / "visualizations"
OUT.mkdir(exist_ok=True)

conn = sqlite3.connect(DB)

top10 = pd.read_sql_query("""
SELECT name, owner, stars
FROM Repositories
ORDER BY stars DESC
LIMIT 10
""", conn)

language = pd.read_sql_query("""
SELECT COALESCE(language, 'Unknown') AS language, COUNT(*) AS repository_count
FROM Repositories
GROUP BY language
HAVING COUNT(*) > 5
ORDER BY repository_count DESC
""", conn)

trend = pd.read_sql_query("""
SELECT substr(created_date, 1, 4) AS year, COUNT(*) AS repositories_created
FROM Repositories
GROUP BY year
ORDER BY year
""", conn)

plt.figure(figsize=(10, 6))
labels = top10["owner"] + "/" + top10["name"]
plt.barh(labels[::-1], top10["stars"][::-1])
plt.xlabel("Stars")
plt.ylabel("Repository")
plt.title("Top 10 GitHub Repositories by Stars")
plt.tight_layout()
plt.savefig(OUT / "top_10_repositories.png", dpi=180)
plt.close()

plt.figure(figsize=(10, 6))
plt.bar(language["language"], language["repository_count"])
plt.xlabel("Programming Language")
plt.ylabel("Repository Count")
plt.title("Languages with More Than 5 Repositories")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig(OUT / "repositories_by_language.png", dpi=180)
plt.close()

plt.figure(figsize=(10, 6))
plt.plot(trend["year"], trend["repositories_created"], marker="o")
plt.xlabel("Creation Year")
plt.ylabel("Repositories Created")
plt.title("Repository Creation Trend Over Time")
plt.tight_layout()
plt.savefig(OUT / "creation_trend.png", dpi=180)
plt.close()

print("Top 10:")
print(top10.to_string(index=False))
print("\nLanguages > 5 repositories:")
print(language.to_string(index=False))
print("\nTotal repositories:", pd.read_sql_query("SELECT COUNT(*) c FROM Repositories", conn).iloc[0,0])
print("Average stars:", round(pd.read_sql_query("SELECT AVG(stars) a FROM Repositories", conn).iloc[0,0],2))
