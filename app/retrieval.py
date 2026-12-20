"""Matches a citizen's question to an entry in the curated knowledge base.
Answers are NEVER generated: they are returned verbatim from the KB."""
import json, re, unicodedata
from difflib import SequenceMatcher
from pathlib import Path

KB_PATH = Path(__file__).resolve().parent.parent / "data" / "knowledge_base.json"
LANGS = ("en", "ur")
LISTS = ("documents", "steps", "mistakes")
TEXTS = ("title", "office", "fee_note")


def _validate(kb: dict) -> None:
    """Fail at startup (not in front of a citizen) if the KB is malformed."""
    ids = set()
    for s in kb["services"]:
        assert s["id"] not in ids, f"duplicate id {s['id']}"
        ids.add(s["id"])
        assert s["aliases"] and s["sources"], f"{s['id']}: aliases/sources missing"
        for k in TEXTS + LISTS:
            for l in LANGS:
                assert s[k][l], f"{s['id']}: {k}.{l} is empty"
        for k in LISTS:
            assert len(s[k]["en"]) == len(s[k]["ur"]), f"{s['id']}: {k} en/ur length differs"


KB = json.loads(KB_PATH.read_text(encoding="utf-8"))
_validate(KB)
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
    tokens = q.split()
    total = 0
    for alias in service["aliases"]:
        a = normalize(alias)
        if not a:
            continue
        if " " + a + " " in q:
            total += len(a) + 3
        elif len(a) >= 4 and a in q:
            total += len(a)
        elif " " not in a and len(a) >= 5 and a.isascii():
            # typo tolerance: "pasport", "domicle", "licens" ...
            if any(abs(len(t) - len(a)) <= 2 and t.isascii()
                   and SequenceMatcher(None, t, a).ratio() >= 0.84 for t in tokens):
                total += len(a) - 1
    return total


def ranked(query: str):
    return sorted(((score(query, s), s["id"]) for s in SERVICES.values()), reverse=True)


def match(query: str):
    """Returns (service_id | None, score). Ties are treated as ambiguous."""
    r = ranked(query)
    best, sid = r[0]
    if best < MIN_SCORE or (len(r) > 1 and r[1][0] == best):
        return None, best
    return sid, best


def candidates(query: str, n: int = 3):
    """Best partial matches, used to offer helpful suggestions instead of guessing."""
    return [sid for sc, sid in ranked(query)[:n] if sc >= MIN_SCORE]


def render(service_id: str, lang: str) -> dict:
    s = SERVICES[service_id]
    return {
        "service_id": s["id"], "icon": s.get("icon", "📄"),
        "title": s["title"][lang], "office": s["office"][lang],
        "documents": s["documents"][lang], "steps": s["steps"][lang],
        "mistakes": s["mistakes"][lang], "fee_note": s["fee_note"][lang],
        "map_query": s.get("map_query"), "sources": s["sources"],
        "verified": s["verified"], "last_verified": s["last_verified"],
        "disclaimer": KB["meta"]["disclaimer_" + lang],
    }
