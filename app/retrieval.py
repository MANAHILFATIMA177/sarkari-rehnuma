"""Matches a citizen's question to an entry in the curated knowledge base.
Answers are NEVER generated: they are returned verbatim from the KB."""
import json, re, unicodedata
from pathlib import Path

KB_PATH = Path(__file__).resolve().parent.parent / "data" / "knowledge_base.json"
KB = json.loads(KB_PATH.read_text(encoding="utf-8"))
SERVICES = {s["id"]: s for s in KB["services"]}

AR_RE = re.compile(r"[\u0600-\u06FF]")
MIN_SCORE = 3


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKC", text).lower()
    text = re.sub(r"[\u064B-\u065F\u0670]", "", text)  # Urdu diacritics
    text = text.replace("ي", "ی").replace("ك", "ک").replace("ۃ", "ہ")
    text = re.sub(r"[^\w\s\u0600-\u06FF-]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def detect_language(text: str) -> str:
    return "ur" if AR_RE.search(text) else "en"


def score(query: str, service: dict) -> int:
    q = " " + normalize(query) + " "
    total = 0
    for alias in service["aliases"]:
        a = normalize(alias)
        if not a:
            continue
        if " " + a + " " in q:
            total += len(a) + 3
        elif len(a) >= 4 and a in q:
            total += len(a)
    return total


def match(query: str):
    """Returns (service_id | None, score)."""
    ranked = sorted(((score(query, s), s["id"]) for s in SERVICES.values()), reverse=True)
    best, sid = ranked[0]
    if best < MIN_SCORE:
        return None, best
    if len(ranked) > 1 and ranked[1][0] == best:  # ambiguous tie
        return None, best
    return sid, best


def render(service_id: str, lang: str) -> dict:
    s = SERVICES[service_id]
    return {
        "service_id": s["id"],
        "title": s["title"][lang],
        "office": s["office"][lang],
        "documents": s["documents"][lang],
        "steps": s["steps"][lang],
        "mistakes": s["mistakes"][lang],
        "fee_note": s["fee_note"][lang],
        "sources": s["sources"],
        "verified": s["verified"],
        "last_verified": s["last_verified"],
        "disclaimer": KB["meta"]["disclaimer_" + lang],
    }
