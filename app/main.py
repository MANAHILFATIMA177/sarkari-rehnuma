import logging, os, time
from collections import defaultdict, deque
from pathlib import Path
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from . import retrieval, storage
from .llm_router import route, provider

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("rehnuma")
app = FastAPI(title="Sarkari Rehnuma", version="2.0.0",
              description="Urdu / Roman Urdu / English assistant for Pakistani government paperwork.")
STATIC = Path(__file__).parent / "static"
LANGS = ("en", "ur")

origins = [o.strip() for o in os.getenv("ALLOWED_ORIGINS", "").split(",") if o.strip()]
if origins:
    app.add_middleware(CORSMiddleware, allow_origins=origins, allow_methods=["GET", "POST"], allow_headers=["*"])

NOT_SURE = {
    "en": "I'm not sure, please confirm with the office. I only answer from verified government sources, and I don't have a verified answer for this yet.",
    "ur": "مجھے یقین نہیں، براہِ کرم دفتر سے تصدیق کر لیں۔ میں صرف مصدقہ سرکاری ذرائع سے جواب دیتا ہوں اور اس بارے میں میرے پاس ابھی تصدیق شدہ جواب نہیں ہے۔",
}

# ---- simple per-IP rate limit (protects the free LLM quota) ----
HITS: dict[str, deque] = defaultdict(deque)
LIMIT, WINDOW = int(os.getenv("RATE_LIMIT", "30")), 60


@app.middleware("http")
async def guard(request: Request, call_next):
    if request.url.path.startswith("/api/") and request.method == "POST":
        ip = (request.headers.get("x-forwarded-for", "").split(",")[0].strip()
              or (request.client.host if request.client else "?"))
        now, q = time.time(), HITS[ip]
        while q and now - q[0] > WINDOW:
            q.popleft()
        if len(q) >= LIMIT:
            return JSONResponse({"detail": "Too many requests. Please wait a minute."}, status_code=429)
        q.append(now)
    resp = await call_next(request)
    resp.headers.update({
        "X-Content-Type-Options": "nosniff", "X-Frame-Options": "DENY",
        "Referrer-Policy": "strict-origin-when-cross-origin",
        "Permissions-Policy": "microphone=(self)",
    })
    return resp


class ChatIn(BaseModel):
    message: str = Field(min_length=1, max_length=500)
    lang: str | None = Field(default=None, pattern="^(en|ur)$")


class FeedbackIn(BaseModel):
    service_id: str
    helpful: bool


def suggestions(lang, ids=None):
    ids = ids or list(retrieval.SERVICES)
    return [{"id": i, "title": retrieval.SERVICES[i]["title"][lang]} for i in ids]


@app.get("/api/health")
def health():
    return {"status": "ok", "services": len(retrieval.SERVICES), "llm_router": provider() or "off"}


@app.get("/api/services")
def services(lang: str = "en"):
    return suggestions(lang if lang in LANGS else "en")


@app.get("/api/services/{service_id}")
def service(service_id: str, lang: str = "en"):
    if service_id not in retrieval.SERVICES:
        raise HTTPException(404, "Unknown service")
    return retrieval.render(service_id, lang if lang in LANGS else "en")


@app.post("/api/chat")
async def chat(body: ChatIn):
    lang = body.lang or retrieval.detect_language(body.message)
    sid, sc = retrieval.match(body.message)
    via = "matcher"
    if sid is None:
        sid = await route(body.message)
        via = "llm" if sid else "none"
    log.info("matched=%s via=%s score=%s len=%d", sid, via, sc, len(body.message))
    if sid is None:
        near = retrieval.candidates(body.message) or None
        return {"found": False, "lang": lang, "message": NOT_SURE[lang], "suggestions": suggestions(lang, near)}
    return {"found": True, "lang": lang, "via": via, "answer": retrieval.render(sid, lang),
            "focus": retrieval.focus(sid, body.message, lang)}


@app.post("/api/feedback", status_code=204)
def feedback(body: FeedbackIn):
    if body.service_id not in retrieval.SERVICES:
        raise HTTPException(404, "Unknown service")
    storage.add_feedback(body.service_id, body.helpful)


@app.get("/api/stats")
def stats():
    return storage.stats()


app.mount("/", StaticFiles(directory=STATIC, html=True), name="static")
