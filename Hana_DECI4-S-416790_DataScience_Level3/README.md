# GitHub Projects Data Science Level 3

This project collects, prepares, stores, analyzes, visualizes, and documents GitHub repository data.

## Main files

`collect_github_data.py` collects public repository information from the GitHub Search API and extracts the required nested values.

`data/github_projects.csv` is the prepared offline snapshot.

`data/github_projects.db` is the SQLite database containing the `Repositories` table.

`sql/analysis_queries.sql` contains the required SQL queries.

`analyze_repositories.py` creates the Matplotlib visualizations.

`visualizations/` contains the generated charts.

`docs/analysis_results.md` contains the interpretation.

`docs/ethics_reflection.md` contains the ethics reflection.

`evidence/git_evidence_checklist.md` explains the screenshots that must be captured from the student's own Git and GitHub account.

## Run the project

```bash
pip install -r requirements.txt
python collect_github_data.py
python analyze_repositories.py
```

The collector uses the public GitHub Search API. API results change over time, so refresh the dataset before a real-world submission if current figures are required.

## Data preparation

Nested `owner` and `license` objects are reduced to `owner.login` and `license.spdx_id`.

Missing values are retained when they represent unavailable metadata.

Duplicate repositories are removed using owner and repository name.

Dates are standardized as `created_date` and `updated_date`.

Metric columns are named `stars`, `forks`, `watchers`, and `open_issues`.

## Source

Primary collection source: GitHub REST API Search Repositories endpoint.

The supplied CSV is an offline 2026 snapshot based on a public GitHub repository leaderboard. The collector script is included so the dataset can be regenerated directly from the API.
