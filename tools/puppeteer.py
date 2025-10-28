import json, subprocess
from pathlib import Path

ART = Path("artifacts")
PAGES = ART / "pages"

def scrape(urls):
    PAGES.mkdir(parents=True, exist_ok=True)
    cmd = ["node", "scripts/scrape.cjs", json.dumps(urls or [])]
    try:
        subprocess.run(cmd, check=False)
    except FileNotFoundError:
        # Node not installed; skip silently but return empty list
        return []
    return [str(p) for p in PAGES.glob("*.html")]
