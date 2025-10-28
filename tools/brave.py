import os, json, requests, time
from pathlib import Path

ART = Path("artifacts")
ART.mkdir(exist_ok=True)

def search(queries, limit: int = 5) -> str:
    api_key = os.getenv("BRAVE_API_KEY")
    if not api_key:
        raise RuntimeError("Missing BRAVE_API_KEY in environment")
    results = []
    for q in queries:
        r = requests.get(
            "https://api.search.brave.com/res/v1/web/search",
            headers={"X-Subscription-Token": api_key},
            params={"q": q, "count": limit}
        )
        r.raise_for_status()
        data = r.json()
        items = [
            {"title": it.get("title"), "url": it.get("url"), "snippet": it.get("snippet")}
            for it in (data.get("web", {}).get("results", []) or [])
        ]
        results.append({"query": q, "items": items})
        time.sleep(0.2)
    out = ART / "search_results.json"
    out.write_text(json.dumps(results, indent=2), encoding="utf-8")
    return str(out)
