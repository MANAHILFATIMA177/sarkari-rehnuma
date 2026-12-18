"""Optional: let Claude choose WHICH KB entry fits a messy question.
Claude returns only an id. It never writes the answer shown to the citizen."""
import os, httpx
from .retrieval import SERVICES

async def route(query: str):
    key = os.getenv("ANTHROPIC_API_KEY")
    if not key:
        return None
    options = "\n".join(f"- {s['id']}: {s['title']['en']}" for s in SERVICES.values())
    prompt = (
        "A citizen in Pakistan wrote this (Urdu, Roman Urdu or English):\n"
        f"\"{query}\"\n\nWhich ONE service id below does it ask about? "
        "Reply with only the id, or NONE if it is unclear or not covered.\n" + options
    )
    try:
        async with httpx.AsyncClient(timeout=10) as c:
            r = await c.post(
                "https://api.anthropic.com/v1/messages",
                headers={"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"},
                json={"model": os.getenv("ANTHROPIC_MODEL", "claude-haiku-4-5"), "max_tokens": 20,
                      "messages": [{"role": "user", "content": prompt}]},
            )
        r.raise_for_status()
        out = r.json()["content"][0]["text"].strip().lower()
        return out if out in SERVICES else None
    except Exception:
        return None
