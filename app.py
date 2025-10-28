# app.py
import argparse
from dotenv import load_dotenv
load_dotenv()
from rich import print
from chains import run_pipeline

def main():
    p = argparse.ArgumentParser(description="Week 1 — MCP-style Agent (LCEL)")
    p.add_argument("--task", required=True)
    args = p.parse_args()
    out = run_pipeline(args.task)
    print("[bold green]✅ Done![/] Notion page:", out.get("notion_url"))
    print("Artifacts:", {k:v for k,v in out.items() if k not in ("notion_url","topic")})

if __name__ == "__main__":
    main()
