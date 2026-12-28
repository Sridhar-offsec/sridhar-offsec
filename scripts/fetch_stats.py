import json
import os
import urllib.request
from datetime import datetime, timezone

GITHUB_USER = os.environ.get("GITHUB_USER", "Sridhar-offsec")

def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "offsec-tracker"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode())

data = {
    "last_updated": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
    "github": {},
    "recent_events": [],
    "tryhackme": {"note": "Ready for badge/public profile link"},
    "peh": {"note": "Manual progress (no public TCM API)"}
}

try:
    profile = fetch_json(f"https://api.github.com/users/{GITHUB_USER}")
    data["github"] = {
        "public_repos": profile.get("public_repos", 0),
        "followers": profile.get("followers", 0),
        "profile_url": profile.get("html_url", "")
    }
    events = fetch_json(f"https://api.github.com/users/{GITHUB_USER}/events/public")
    data["recent_events"] = [
        {
            "type": e.get("type"),
            "repo": e.get("repo", {}).get("name"),
            "date": e.get("created_at", "")[:10]
        }
        for e in events[:15]
    ]
except Exception as ex:
    data["github"]["error"] = str(ex)

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)

print("Updated data.json successfully.")
