import os, json
from openai import OpenAI

client = OpenAI(
    base_url=os.getenv("OLLAMA_BASE_URL"),
    api_key=os.getenv("OPENAI_API_KEY", "ollama")
)

MODEL = os.getenv("OLLAMA_MODEL", "mistral")

def llm(prompt: str) -> str:
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role":"user","content":prompt}],
        temperature=0.2,
    )
    return resp.choices[0].message.content.strip()

PLAN_PROMPT = """You are a planning assistant.
Task: {task}
Produce 5-7 numbered, terse steps using these tools in this order:
1) Brave Search  2) GitHub  3) Puppeteer  4) Filesystem  5) Reason/Summarize  6) Notion
Output strict JSON with keys: "topic","steps","queries","repos","candidate_urls".
If unsure, make reasonable defaults.
"""

SUM_PROMPT = """Summarize findings into concise bullets (<=10), include top links, and a short 'Why it matters'.
Use the merged context below:
---
{context}
"""

def plan(task: str) -> dict:
    txt = llm(PLAN_PROMPT.format(task=task)).strip()
    if txt.startswith("```"):
        txt = txt.strip("`")
        txt = txt.replace("json\n", "").replace("json", "")
    try:
        return json.loads(txt)
    except Exception:
        return {"topic": task, "steps": [], "queries": [task], "repos": [], "candidate_urls": []}

def summarize(context_md_path: str) -> str:
    with open(context_md_path, "r", encoding="utf-8") as f:
        ctx = f.read()
    return llm(SUM_PROMPT.format(context=ctx))
