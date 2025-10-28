# Module 1 MVP — Agent Workflows & Local LLMs

## What this does
Runs a local LLM (Ollama) and orchestrates six tools:
Brave Search → GitHub → Puppeteer → Filesystem → Sequential Thinking → Notion.

## Quick start (VS Code friendly)
1. Install **Ollama** and pull a small model:
   ```bash
   ollama pull mistral
   ollama serve
   ```
2. Python env:
   ```bash
   python -m venv .venv && source .venv/bin/activate   # Windows: .\.venv\Scripts\activate
   pip install -r requirements.txt
   cp .env.example .env && code .
   ```
   Fill `.env` with your keys (Brave, Notion, etc.).
3. (Optional) Puppeteer:
   ```bash
   npm install
   ```
4. Run:
   ```bash
   python app.py --task "Research MCP-style AI agents and document best practices"
   ```

## Artifacts
- `artifacts/search_results.json`
- `artifacts/github_snippets.md`
- `artifacts/pages/*.html`
- `artifacts/context.md`
- `artifacts/summary.md`

## Notes
- If Notion env vars are missing, the run completes and prints a message instead of a URL.
- If Node/Puppeteer isn’t installed, scraping is skipped gracefully.
