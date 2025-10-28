import json, pathlib
from planners.sequential import plan, summarize
from tools import brave, github, puppeteer, fs, notion

def run_pipeline(task: str) -> dict:
    # 1) Plan
    pl = plan(task)
    topic = pl.get("topic", task)
    queries = pl.get("queries", [task])
    repos = pl.get("repos", ["langchain-ai/langchain"])
    candidate_urls = pl.get("candidate_urls", [])

    # 2) Search
    search_path = brave.search(queries)

    # 3) GitHub
    github_path = github.collect(repos)

    # 4) Scrape (use plan URLs, else derive from search results)
    if not candidate_urls:
        data = json.loads(pathlib.Path(search_path).read_text(encoding="utf-8"))
        candidate_urls = [it["url"] for blk in data for it in blk.get("items", [])[:2]][:3]
    scraped = puppeteer.scrape(candidate_urls)

    # 5) Aggregate
    ctx_path = fs.aggregate()

    # 6) Reason / Summarize
    summary = summarize(ctx_path)
    sum_path = "artifacts/summary.md"
    pathlib.Path(sum_path).write_text(summary, encoding="utf-8")

    # 7) Publish to Notion
    notion_url = notion.publish(topic, summary)

    return {
        "topic": topic,
        "search": search_path,
        "github": github_path,
        "scraped": scraped,
        "context": ctx_path,
        "summary": sum_path,
        "notion_url": notion_url
    }
