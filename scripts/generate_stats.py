import os
import json
import urllib.request
from pathlib import Path

USERNAME = "mukundanvs"

def fetch(url):
    headers = {"User-Agent": USERNAME}
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request) as response:
        return json.load(response)

user = fetch(f"https://api.github.com/users/{USERNAME}")
repos = []
page = 1

while True:
    batch = fetch(
        f"https://api.github.com/users/{USERNAME}/repos?per_page=100&page={page}"
    )
    repos.extend(batch)
    if len(batch) < 100:
        break
    page += 1

stars = sum(repo["stargazers_count"] for repo in repos)
forks = sum(repo["forks_count"] for repo in repos)
original = sum(not repo["fork"] for repo in repos)

svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="500" height="230" viewBox="0 0 500 230">
  <rect width="499" height="229" x=".5" y=".5" rx="12" fill="#0d1117" stroke="#30363d"/>
  <g font-family="Arial, sans-serif">
    <text x="25" y="35" fill="#58a6ff" font-size="20" font-weight="bold">GitHub Statistics</text>
    <g fill="#c9d1d9" font-size="15">
      <text x="25" y="75">Public repositories</text>
      <text x="25" y="105">Non-fork repositories</text>
      <text x="25" y="135">Total repository stars</text>
      <text x="25" y="165">Total repository forks</text>
      <text x="25" y="195">Followers</text>
    </g>
    <g fill="#58a6ff" font-size="15" text-anchor="end">
      <text x="470" y="75">{user["public_repos"]}</text>
      <text x="470" y="105">{original}</text>
      <text x="470" y="135">{stars}</text>
      <text x="470" y="165">{forks}</text>
      <text x="470" y="195">{user["followers"]}</text>
    </g>
  </g>
</svg>
"""

Path("assets").mkdir(exist_ok=True)
Path("assets/github-stats.svg").write_text(svg, encoding="utf-8")
