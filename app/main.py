import logging
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from . import retrieval
from .llm_router import route

log = logging.getLogger("rehnuma")
app = FastAPI(title="Sarkari Rehnuma", version="1.0.0")
STATIC = Path(__file__).parent / "static"

NOT_SURE = {
    "en": "I'm not sure, please confirm with the office. I only answer from verified government sources, and I don't have a verified answer for this yet.",
    "ur": "مجھے یقین نہیں، براہِ کرم دفتر سے تصدیق کر لیں۔ میں صرف مصدقہ سرکاری ذرائع سے جواب دیتا ہوں اور اس بارے میں میرے پاس ابھی تصدیق شدہ جواب نہیں ہے۔",
}

class ChatIn(BaseModel):
    message: str = Field(min_length=1, max_length=500)
    lang: str | None = Field(default=None, pattern="^(en|ur)$")

@app.get("/api/health")
def health():
    return {"status": "ok", "services": len(retrieval.SERVICES)}

@app.get("/api/services")
def services(lang: str = "en"):
    lang = lang if lang in ("en", "ur") else "en"
    return [{"id": s["id"], "title": s["title"][lang]} for s in retrieval.SERVICES.values()]

@app.post("/api/chat")
async def chat(body: ChatIn):
    lang = body.lang or retrieval.detect_language(body.message)
    sid, sc = retrieval.match(body.message)
    if sid is None:
        sid = await route(body.message)
    log.info("q=%r matched=%s score=%s", body.message[:80], sid, sc)
    if sid is None:
        return {"found": False, "lang": lang, "message": NOT_SURE[lang],
                "suggestions": [{"id": s["id"], "title": s["title"][lang]} for s in retrieval.SERVICES.values()]}
    return {"found": True, "lang": lang, "answer": retrieval.render(sid, lang)}

app.mount("/", StaticFiles(directory=STATIC, html=True), name="static")
