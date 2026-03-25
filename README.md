# ⚡ GitHub Action Scraper Template

> Run web scrapers on a schedule using GitHub Actions — **free**, no server needed.

GitHub gives you **2,000 minutes/month** of free Actions time. That's enough to run a scraper every hour, 24/7, for free.

## How It Works

```
GitHub Actions (cron schedule) → Python script → Data saved to repo → Auto-commit
```

No AWS. No Docker. No server. Just push code and it runs.

## Quick Start

1. **Fork this repo** (or use as template)
2. Edit `scraper.py` with your scraping logic
3. Edit `.github/workflows/scrape.yml` for your schedule
4. Push. It runs automatically.

## Example: Scrape Bitcoin Price Every Hour

### `scraper.py`
```python
import requests
import json
from datetime import datetime

def scrape():
    data = requests.get(
        "https://api.coingecko.com/api/v3/simple/price",
        params={"ids": "bitcoin", "vs_currencies": "usd"}
    ).json()
    
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "bitcoin_usd": data["bitcoin"]["usd"]
    }
    
    # Append to data file
    try:
        with open("data/prices.json", "r") as f:
            history = json.load(f)
    except FileNotFoundError:
        history = []
    
    history.append(entry)
    
    with open("data/prices.json", "w") as f:
        json.dump(history, f, indent=2)
    
    print(f"Scraped: BTC = ${entry['bitcoin_usd']:,}")

if __name__ == "__main__":
    scrape()
```

### `.github/workflows/scrape.yml`
```yaml
name: Scrape Data
on:
  schedule:
    - cron: '0 * * * *'  # Every hour
  workflow_dispatch:       # Manual trigger

jobs:
  scrape:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: pip install requests
      - run: python scraper.py
      - name: Commit data
        run: |
          git config user.name "GitHub Action"
          git config user.email "action@github.com"
          git add -A
          git diff --staged --quiet || git commit -m "Update data $(date -u +%Y-%m-%dT%H:%M)"
          git push
```

## More Examples

### Scrape HN Front Page Daily
```python
import requests
ids = requests.get("https://hacker-news.firebaseio.com/v0/topstories.json").json()[:30]
stories = []
for id in ids:
    story = requests.get(f"https://hacker-news.firebaseio.com/v0/item/{id}.json").json()
    stories.append({"title": story.get("title"), "url": story.get("url"), "score": story.get("score")})
```

### Track Exchange Rates
```python
rates = requests.get("https://open.er-api.com/v6/latest/USD").json()["rates"]
# Save EUR, GBP, JPY rates
```

### Monitor Earthquake Activity
```python
data = requests.get("https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&limit=10").json()
```

## Scheduling Cheat Sheet

| Schedule | Cron Expression |
|----------|----------------|
| Every hour | `0 * * * *` |
| Every 6 hours | `0 */6 * * *` |
| Daily at midnight | `0 0 * * *` |
| Weekly on Monday | `0 0 * * 1` |
| Every 15 min | `*/15 * * * *` |

## Why This Approach?

- **Free**: 2,000 min/month on GitHub Free
- **No server**: No AWS/GCP/Docker needed
- **Versioned data**: Every scrape is a git commit
- **Reliable**: GitHub Actions has 99.9% uptime
- **Portable**: Just YAML + Python, move anywhere

## Related

- [Awesome Scraping APIs](https://github.com/Spinov001/awesome-scraping-apis) — APIs that replace scraping
- [Awesome No-Auth APIs](https://github.com/Spinov001/awesome-no-auth-apis) — APIs without authentication
- [Python API Client Template](https://github.com/Spinov001/python-api-client-template) — Production-ready wrapper

## License

MIT — Built by [Spinov001](https://github.com/Spinov001)
