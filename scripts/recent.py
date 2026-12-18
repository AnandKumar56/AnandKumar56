"""Update the latest three public project commits, leaving the README untouched on failure."""
import json, re
from datetime import datetime
from pathlib import Path
from urllib.request import Request, urlopen

BASE = "https://github.com/AnandKumar56"
NAMES = {
    "airhabit": "AirHabit",
    "Disha": "Disha",
    "agentic-ai-rag-chatbot": "Agentic RAG",
    "carousel-automation": "Carousel renderer",
    "linux-hardware-assistant": "Linux hardware assistant",
    "stroke-prediction-deep-fusion": "Stroke prediction",
    "gemini-sql-assistant": "Gemini SQL Assistant",
    "Prediction-of-Disease-Outbreaks-Using-ML": "Disease prediction",
    "Implementation_of_Chatbot_Using_NLP": "Intent chatbot",
}
def fetch(repo):
    # Unauthenticated access keeps private repositories out, even if visibility changes.
    req = Request(f"https://api.github.com/repos/AnandKumar56/{repo}/commits?per_page=1",
                  headers={"User-Agent":"AnandKumar56-profile"})
    with urlopen(req, timeout=12) as res:
        if res.url != req.full_url:
            raise ValueError("Repository moved. Review the allowlist.")
        commit = json.load(res)[0]
    return commit["sha"], commit["commit"]["committer"]["date"]

def update(get=fetch, readme=Path(__file__).resolve().parents[1]/"README.md"):
    entries = []
    for repo,label in NAMES.items():
        sha, stamp = get(repo)
        if not re.fullmatch("[a-f0-9]{40}",sha):
            raise ValueError(repo)
        dt = datetime.strptime(stamp,"%Y-%m-%dT%H:%M:%SZ")
        entries.append((dt,f'<a href="{BASE}/{repo}/commit/{sha}">{label}</a> · {dt:%d %b %Y}'))
    start, end = "<!-- recent:start -->","<!-- recent:end -->"
    before = readme.read_text(encoding="utf-8")
    if before.count(start)!=1 or before.count(end)!=1 or before.index(start)>before.index(end):
        raise ValueError("Check recent markers")
    rows = "<br>\n".join(s for _,s in sorted(entries,reverse=True)[:3])
    after = before.split(start)[0]+start+"\n<p>"+rows+"</p>\n"+end+before.split(end)[1]
    if after!=before:
        readme.write_text(after,encoding="utf-8")
if __name__=="__main__":
    update()
