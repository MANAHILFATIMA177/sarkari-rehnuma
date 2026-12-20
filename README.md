<div align="center">

# Sarkari Rehnuma | سرکاری رہنما

### Your government paperwork, explained in your own language.

Ask in **Urdu**, **Roman Urdu** or **English** (type or speak) and get the office, documents, steps and common mistakes for CNIC, B-Form, domicile, birth certificate, CNIC renewal, passport, driving licence and marriage certificate. Every answer comes from a human-reviewed, source-linked knowledge base, never from a guess.

**100% free stack · no paid API required · installable offline-ready PWA**

</div>

## The problem
Getting a CNIC, B-Form or domicile should be routine, yet information is scattered, mostly English and outdated. Citizens make repeat trips because of one missing document, or pay middlemen just to learn what is required. First-time applicants, elderly and low-literacy citizens and people in smaller towns are hurt most.

## Our solution
A citizen types or says *"mujhe domicile banwana hai"* and gets: the **office to visit**, a **tick-off checklist** (saved on their device), **steps**, a **"mistakes to avoid"** box, **official source links**, a **map link to find the office**, and a reminder to confirm locally. If there is no verified answer, it says **"I'm not sure, please confirm with the office"** instead of guessing.

## Features
| Feature | Why it matters |
|---|---|
| Urdu / Roman Urdu / English input, **typo tolerant** ("pasport", "domicle") | People type the way they speak |
| **Voice input and listen-aloud** (browser built-ins, free) | Helps low-literacy users |
| Answers **only from a curated KB** | Nothing invented: no fake documents or fees |
| Honest **"not sure"** fallback with nearest suggestions | Never guesses |
| Source links + verified badge on every answer | Checkable and transparent |
| Checklist with progress bar, saved locally | Resume later, no account |
| **WhatsApp share, print, find-office map link** | Fits how people actually share |
| 👍/👎 feedback, anonymous stats at `/api/stats` | Shows which answers need review |
| Installable **PWA**, works offline for visited pages | Patchy connectivity in small towns |
| Rate limiting, security headers, KB validation at startup, CI | Production hygiene |

## How it works
```mermaid
flowchart TD
    A[Citizen types or speaks] --> B[Normalise text, detect language]
    B --> C{Alias + typo matcher<br/>finds one clear service?}
    C -- Yes --> E[Fetch entry from KB]
    C -- No --> D{Free LLM key set?}
    D -- Yes --> F[LLM returns a service ID or NONE]
    D -- No --> G
    F -- ID --> E
    F -- NONE --> G[I'm not sure + nearest suggestions]
    E --> H[Return KB text verbatim]
```
The model is a **router, not a writer**. The text a citizen reads always comes word for word from `data/knowledge_base.json`.

## Free stack
| Layer | Tool (all free) |
|---|---|
| Backend | Python 3.12, FastAPI, SQLite (feedback) |
| Matching | Normalised aliases + `difflib` fuzzy matching (stdlib, no ML) |
| Optional LLM router | **Groq** or **Google Gemini** free tiers |
| Voice | Web Speech API (built into Chrome/Edge/Android) |
| Maps | Google Maps search link (no API key) |
| Frontend | Dependency-free HTML/CSS/JS, PWA |
| CI / hosting | GitHub Actions, Render / Hugging Face Spaces free tiers |

## Quick start
```bash
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload                          # http://localhost:8000
pytest                                                 # 27 tests
```
Works immediately with no keys. For the optional LLM router copy `.env.example` to `.env`, add a free **Groq** or **Gemini** key, and export it before starting. Check `/api/health` → `"llm_router": "groq"`. If a model name is retired, change `GROQ_MODEL` / `GEMINI_MODEL`.

## Deploy (free)
**Render:** push to GitHub → *New → Blueprint* → pick the repo (reads `render.yaml`). Optionally add `GROQ_API_KEY` in Environment. Free services sleep when idle, so open the URL before your demo.

**Hugging Face Spaces:** create a *Docker* Space, upload the repo, set `PORT` to `7860` in Space variables.

**Anywhere with Docker:** `docker build -t sarkari-rehnuma . && docker run -p 8000:8000 sarkari-rehnuma`

> Feedback is stored in SQLite under the system temp dir (set `DB_PATH` to change it). On free hosts it resets on redeploy, which is fine for a demo.

## API
| Endpoint | Purpose |
|---|---|
| `POST /api/chat` `{message, lang?}` | Match a question → `found`, `answer` or `suggestions` |
| `GET /api/services?lang=ur` | List services (id, icon, title) |
| `GET /api/services/{id}?lang=ur` | Full answer for one service |
| `POST /api/feedback` `{service_id, helpful}` | Anonymous vote |
| `GET /api/stats` | Aggregate votes |
| `GET /api/health` | Health check and router status |

Interactive docs are at `/docs`.

## Knowledge base: be honest about verification
All 8 entries are written conservatively and show **"Not yet verified"** until a team member checks each against its official source, fixes any difference in both `en` and `ur`, and sets `"verified": true` and `"last_verified": "YYYY-MM-DD"`. The app refuses to start if an entry is missing a field or its English and Urdu lists differ in length. To add a service, copy an entry, add aliases (Urdu, Roman Urdu, misspellings), add sources, and add a test.

## Safety and trust principles
1. No generated answers: citizens only see human-reviewed text.
2. Fail honestly: unknown or ambiguous questions get "I'm not sure".
3. Show the source and the freshness of every answer.
4. Always remind users to confirm with the office.
5. No accounts. Questions are not stored; logs hold only the match result and message length. Feedback holds only service id and a yes/no.

## Roadmap
- [ ] Province-specific entries · [ ] full Roman Urdu answers · [ ] WhatsApp bot
- [ ] Reviewer admin panel · [ ] scheduled checks for changed source pages

## Disclaimer
Independent project, **not an official government service**. Requirements and fees vary by province, district and office. Always confirm before you travel or pay.

MIT License · Built for the **GovTech** track
