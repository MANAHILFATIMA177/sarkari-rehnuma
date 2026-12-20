"""Optional, FREE-tier LLM routing. The model only picks WHICH KB entry fits a messy
question and returns an id. It never writes the answer shown to the citizen.

Providers (both have free tiers, no card needed):
  GROQ_API_KEY    -> https://console.groq.com
  GEMINI_API_KEY  -> https://aistudio.google.com/apikey
With no key the app still works through the built-in matcher."""
import os, re, httpx
from .retrieval import SERVICES

TIMEOUT = 8


def _prompt(query: str) -> str:
    options = "\n".join(f"- {s['id']}: {s['title']['en']}" for s in SERVICES.values())
    return ("A citizen in Pakistan wrote this (Urdu, Roman Urdu or English):\n"
            f"\"{query}\"\n\nWhich ONE service id below does it ask about? "
            "Reply with only the id, or NONE if it is unclear or not covered.\n" + options)


def _parse(text: str):
    text = text.strip().lower()
    for sid in sorted(SERVICES, key=len, reverse=True):
        if re.search(rf"\b{re.escape(sid)}\b", text):
            return sid
    return None


async def _groq(client, key, prompt):
    r = await client.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {key}"},
        json={"model": os.getenv("GROQ_MODEL", "llama-3.1-8b-instant"), "temperature": 0,
              "max_tokens": 20, "messages": [{"role": "user", "content": prompt}]})
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]


async def _gemini(client, key, prompt):
    model = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
    r = await client.post(
        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
        headers={"x-goog-api-key": key},
        json={"contents": [{"parts": [{"text": prompt}]}],
              "generationConfig": {"temperature": 0, "maxOutputTokens": 20}})
    r.raise_for_status()
    return r.json()["candidates"][0]["content"]["parts"][0]["text"]


def provider() -> str | None:
    if os.getenv("GROQ_API_KEY"):
        return "groq"
    if os.getenv("GEMINI_API_KEY"):
        return "gemini"
    return None


async def route(query: str):
    p = provider()
    if not p:
        return None
    try:
        async with httpx.AsyncClient(timeout=TIMEOUT) as c:
            fn, key = (_groq, os.environ["GROQ_API_KEY"]) if p == "groq" else (_gemini, os.environ["GEMINI_API_KEY"])
            return _parse(await fn(c, key, _prompt(query)))
    except Exception:
        return None  # any failure -> honest "not sure", never a guess
