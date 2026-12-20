"""Matches a citizen's question to an entry in the curated knowledge base.
Answers are NEVER generated: they are returned verbatim from the KB."""
import json, re, unicodedata
from difflib import SequenceMatcher
from pathlib import Path

KB_PATH = Path(__file__).resolve().parent.parent / "data" / "knowledge_base.json"
LANGS = ("en", "ur")
LISTS = ("documents", "steps", "mistakes")
TEXTS = ("title", "office", "fee_note")


# ---- what the citizen is actually asking (English / Roman Urdu / Urdu keywords) ----
INTENTS = {
    "parents": ["parent", "parents", "walid", "walida", "waldain", "valdain", "maa", "baap", "abu", "ammi",
                "mother", "father", "mom", "dad", "guardian", "والدین", "والد", "والدہ", "ماں", "باپ", "امی", "ابو"],
    "abroad": ["bahir", "bahar", "abroad", "videsh", "overseas", "visa", "باہر", "بیرون", "ویزا"],
    "documents": ["document", "documents", "kagzat", "kaghzat", "kagaz", "kaghaz", "dastavez", "dastaweez",
                  "chahiye", "chahiyen", "chahye", "required", "requirement", "requirements", "need",
                  "کاغذات", "دستاویزات", "چاہیے", "چاہئیں", "درکار"],
    "steps": ["process", "tareeqa", "tareeka", "tariqa", "procedure", "steps", "kaise", "kese", "kaisay",
              "how", "طریقہ", "کیسے", "مراحل"],
    "fee": ["fee", "fees", "kharcha", "kharch", "paisay", "paise", "cost", "price", "charges",
            "فیس", "خرچ", "خرچہ", "پیسے"],
    "time": ["kitne din", "kitna time", "kitna waqt", "how long", "days", "jaldi", "urgent", "muddat",
             "کتنے دن", "کتنا وقت", "وقت", "جلدی", "مدت"],
    "office": ["kahan", "kahaan", "where", "office", "daftar", "jagah", "کہاں", "دفتر", "جگہ"],
    "online": ["online", "portal", "app", "آن لائن", "پورٹل", "ایپ"],
    "mistakes": ["mistake", "mistakes", "ghalti", "galti", "reject", "rejected", "wapis", "غلطی", "غلطیاں", "مسترد"],
}
INTENT_ORDER = list(INTENTS)
LABELS = {
    "documents": {"en": "Documents you need", "ur": "ضروری دستاویزات"},
    "steps": {"en": "Steps", "ur": "مراحل"},
    "fee": {"en": "Fee", "ur": "فیس"},
    "office": {"en": "Where to go", "ur": "کہاں جانا ہے"},
    "online": {"en": "Online or in person", "ur": "آن لائن یا دفتر"},
    "mistakes": {"en": "Mistakes to avoid", "ur": "عام غلطیاں"},
    "parents": {"en": "Do parents need to come?", "ur": "کیا والدین کا ساتھ جانا ضروری ہے؟"},
    "abroad": {"en": "Going abroad", "ur": "بیرونِ ملک جانے کے لیے"},
    "time": {"en": "How long it takes", "ur": "کتنا وقت لگتا ہے"},
}
NO_DATA = {
    "en": "I don't have a verified answer for this point yet. Please check the official source or ask at the office.",
    "ur": "اس نکتے کا میرے پاس ابھی تصدیق شدہ جواب نہیں ہے۔ براہِ کرم سرکاری ذریعے سے دیکھ لیں یا دفتر سے پوچھ لیں۔",
}

# Words people use when typing Urdu in English letters. Two or more of these => reply in Urdu.
ROMAN_URDU = {
    "mn", "mein", "ne", "hai", "hain", "hoga", "hoa", "kya", "kia", "kiya", "chahiye", "chahiyen", "chahye",
    "zaroori", "zarori", "zaruri", "jana", "jaana", "jaaana", "saath", "sath", "aur", "mujhe", "mjhe", "meri",
    "mera", "mere", "banwana", "bnwana", "banwaana", "bnwaana", "karna", "krna", "kese", "kaise", "kaisay",
    "kitna", "kitni", "kitne", "kab", "kahan", "kahaan", "bahir", "bahar", "liye", "liya", "uske", "iske",
    "toa", "nahi", "nhi", "agar", "wala", "wali", "bachay", "bachon", "walid", "walida", "ammi", "abu",
    "karwana", "krwana", "lena", "dena", "batao", "bataiye", "btao", "hota", "hoti", "kar", "karni",
}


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
        for k, f in s.get("faqs", {}).items():
            assert k in INTENTS, f"{s['id']}: faq '{k}' is not a known intent"
            assert f["en"] and f["ur"] and len(f["en"]) == len(f["ur"]), f"{s['id']}: faq {k} en/ur mismatch"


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
    """Urdu script -> ur. Roman Urdu (Urdu typed in English letters) -> ur as well,
    so the person gets the answer in Urdu script. Everything else -> en."""
    if AR_RE.search(text):
        return "ur"
    words = set(re.findall(r"[a-z]+", normalize(text)))
    return "ur" if len(words & ROMAN_URDU) >= 2 else "en"


def detect_intents(query: str) -> list[str]:
    """Which parts of the paperwork is the person asking about? (may be several)"""
    q = " " + normalize(query) + " "
    found = []
    for intent in INTENT_ORDER:
        for w in INTENTS[intent]:
            w = normalize(w)
            if " " + w + " " in q or (len(w) >= 5 and w in q) or (not w.isascii() and w in q):
                found.append(intent)
                break
    return found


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
        "service_id": s["id"],
        "title": s["title"][lang], "office": s["office"][lang],
        "documents": s["documents"][lang], "steps": s["steps"][lang],
        "mistakes": s["mistakes"][lang], "fee_note": s["fee_note"][lang],
        "map_query": s.get("map_query"), "sources": s["sources"],
        "verified": s["verified"], "last_verified": s["last_verified"],
        "disclaimer": KB["meta"]["disclaimer_" + lang],
    }


def focus(service_id: str, query: str, lang: str) -> list[dict]:
    """Direct answer to what was actually asked, built only from the knowledge base.
    Returns [] when the question names no specific part (then the full guide is shown)."""
    s = SERVICES[service_id]
    faqs = s.get("faqs", {})
    intents = detect_intents(query)
    # a question about parents/abroad is answered by its own FAQ first, then the rest
    intents.sort(key=lambda i: (i not in faqs, INTENT_ORDER.index(i)))
    blocks = []
    for i in intents:
        if i in faqs:
            blocks.append({"intent": i, "heading": LABELS[i][lang], "lines": faqs[i][lang]})
        elif i in ("documents", "steps", "mistakes"):
            blocks.append({"intent": i, "heading": LABELS[i][lang], "items": s[i][lang]})
        elif i == "fee":
            blocks.append({"intent": i, "heading": LABELS[i][lang], "lines": [s["fee_note"][lang]]})
        elif i in ("office", "online"):
            blocks.append({"intent": i, "heading": LABELS[i][lang], "lines": [s["office"][lang]]})
        elif i == "time":
            blocks.append({"intent": i, "heading": LABELS[i][lang], "lines": [NO_DATA[lang]]})
        elif i == "parents":  # no dedicated FAQ: the document list already names the parents' papers
            blocks.append({"intent": i, "heading": LABELS["documents"][lang], "items": s["documents"][lang]})
    seen, out = set(), []
    for b in blocks:  # avoid showing the same block twice
        key = (b["heading"], tuple(b.get("items", b.get("lines", []))))
        if key not in seen:
            seen.add(key)
            out.append(b)
    return out
