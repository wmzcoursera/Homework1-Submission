import os, datetime
from pathlib import Path
from notion_client import Client

notion = Client(auth=os.getenv("NOTION_TOKEN"))
DB_ID = os.getenv("NOTION_DB_ID")

def publish(topic: str, summary_md: str) -> str:
    if not (DB_ID and os.getenv("NOTION_TOKEN")):
        return "(Notion disabled: missing NOTION_TOKEN/NOTION_DB_ID)"
    blocks = []
    for line in summary_md.splitlines():
        if not line.strip():
            blocks.append({"object":"block","type":"paragraph","paragraph":{"rich_text":[]}})
        else:
            blocks.append({"object":"block","type":"paragraph",
                           "paragraph":{"rich_text":[{"type":"text","text":{"content":line}}]}})
    page = notion.pages.create(
        parent={"database_id": DB_ID},
        properties={
            "Name": {"title":[{"type":"text","text":{"content":topic[:100]}}]},
            "Run At": {"date": {"start": datetime.datetime.utcnow().isoformat() }},
            "Status": {"select": {"name": "Published"}}
        },
        children=blocks[:90]
    )
    return page.get("url", "")
