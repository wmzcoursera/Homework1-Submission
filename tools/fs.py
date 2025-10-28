from pathlib import Path
import json

ART = Path("artifacts")
ART.mkdir(exist_ok=True)

def aggregate() -> str:
    parts = ["# Aggregated Context"]
    sr = ART / "search_results.json"
    if sr.exists():
        data = json.loads(sr.read_text(encoding="utf-8"))
        parts.append("## Search Results")
        for blk in data:
            parts.append(f"### {blk['query']}")
            for it in blk.get("items", [])[:5]:
                parts.append(f"- {it['title']} — {it['url']}")
    gh = ART / "github_snippets.md"
    if gh.exists():
        parts.append("\n## GitHub Snippets")
        parts.append(gh.read_text(encoding="utf-8")[:5000])
    pages = list((ART / "pages").glob("*.html"))
    if pages:
        parts.append("\n## Scraped Pages")
        for p in pages[:5]:
            parts.append(f"- {p.name}")
    out = ART / "context.md"
    out.write_text("\n".join(parts), encoding="utf-8")
    return str(out)
