import requests
import pandas as pd
from datetime import datetime, timezone

API_URL = "https://api.github.com/search/repositories"
QUERY = "stars:>10000"
PER_PAGE = 100

def collect():
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "github-project-data-science"
    }
    params = {"q": QUERY, "sort": "stars", "order": "desc", "per_page": PER_PAGE, "page": 1}
    response = requests.get(API_URL, headers=headers, params=params, timeout=30)
    response.raise_for_status()
    items = response.json()["items"]

    records = []
    for r in items:
        owner = r.get("owner") or {}
        license_obj = r.get("license") or {}
        records.append({
            "name": r.get("name"),
            "owner": owner.get("login"),
            "stars": r.get("stargazers_count"),
            "forks": r.get("forks_count"),
            "watchers": r.get("watchers_count"),
            "open_issues": r.get("open_issues_count"),
            "language": r.get("language"),
            "license": license_obj.get("spdx_id"),
            "created_date": r.get("created_at"),
            "updated_date": r.get("updated_at")
        })

    df = pd.DataFrame(records)
    df["created_date"] = pd.to_datetime(df["created_date"], utc=True).dt.date
    df["updated_date"] = pd.to_datetime(df["updated_date"], utc=True).dt.date

    df = df.drop_duplicates(subset=["owner", "name"])
    df.to_csv("data/github_projects.csv", index=False)
    print(f"Saved {len(df)} repositories to data/github_projects.csv")
    print("Collected at:", datetime.now(timezone.utc).isoformat())

if __name__ == "__main__":
    collect()
