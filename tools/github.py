import os, requests
from pathlib import Path

ART = Path("artifacts")
ART.mkdir(exist_ok=True)

def collect(repos=None, max_files: int = 2) -> str:
    token = os.getenv("GITHUB_TOKEN")
    hdr = {"Authorization": f"Bearer {token}"} if token else {}
    md = ["# GitHub snippets"]
    repos = repos or []
    for full in repos[:3]:
        if "/" not in full: 
            continue
        owner, repo = full.split("/", 1)
        # README
        r = requests.get(f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/README.md", headers=hdr)
        if r.ok:
            md.append(f"\n## {full} README\n")
            md.append(r.text[:2000])
        # Top-level contents
        c = requests.get(f"https://api.github.com/repos/{owner}/{repo}/contents/", headers=hdr)
        if c.ok:
            for it in c.json()[:max_files]:
                if it.get("type") == "file" and it["name"].endswith((".md",".py",".ts",".js")):
                    raw = requests.get(it["download_url"], headers=hdr)
                    if raw.ok:
                        md.append(f"\n### {full}/{it['name']}\n")
                        md.append("```text\n" + raw.text[:1500] + "\n```\n")
    out = ART / "github_snippets.md"
    out.write_text("\n".join(md), encoding="utf-8")
    return str(out)
