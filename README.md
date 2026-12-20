<div align="center">

# Sarkari Rehnuma
### سرکاری رہنما

**Government paperwork, explained in the language citizens actually speak.**

Ask in Urdu, Roman Urdu or English, by typing or by voice. Get the office, the documents, the steps and the common mistakes for the services Pakistanis need most. Every answer is drawn from a human-reviewed, source-linked knowledge base. Nothing is generated, so nothing is invented.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)
![Tests](https://img.shields.io/badge/tests-30%20passing-0b5d3b)
![Docker](https://img.shields.io/badge/Docker-ready-2496ED?logo=docker&logoColor=white)
![Cost](https://img.shields.io/badge/running%20cost-%240-0b5d3b)
![License](https://img.shields.io/badge/license-MIT-lightgrey)
![Track](https://img.shields.io/badge/track-GovTech-c8962a)

**Live demo:** https://YOUR-APP.onrender.com

[The problem](#the-problem) | [Solution](#our-solution) | [Features](#features) | [Architecture](#architecture) | [Quick start](#quick-start) | [Deploy](#deployment) | [API](#api-reference) | [Roadmap](#roadmap)

</div>

---

## The problem

Getting a CNIC, B-Form or domicile should be routine. For millions of people it is not.

| Pain point | Consequence |
|---|---|
| Information is scattered, mostly in English, and often outdated | Citizens cannot tell what is actually required |
| One missing document means being turned away | Repeat trips, lost wages, lost days |
| Official websites are hard to navigate | People pay agents and middlemen just to learn the requirements |
| The hardest hit are first-time applicants, elderly citizens, low-literacy families and residents of smaller towns | The people who most need access are served worst |

## Our solution

Sarkari Rehnuma talks to citizens the way they talk. A citizen writes or says *"meri shaadi hui hai, CNIC pe husband ka naam likhwana hai"* and receives:

- The **office** to visit
- A **tick-off checklist** of documents, saved on their own device
- The **step-by-step process**
- A **"mistakes to avoid"** panel that targets the exact reasons people are turned away
- **Official source links** and a verification badge
- Tools to **listen**, **share on WhatsApp**, **print** and **find the nearest office**

When the system has no verified answer it says so, plainly, and points the citizen to the office. It never guesses.

## Features

| Capability | Why it matters |
|---|---|
| Urdu, Roman Urdu and English input | Citizens type the way they speak |
| Typo tolerance ("pasport", "domicle", "licens") | Real input is messy |
| Voice input with a live listening panel | Removes the typing barrier |
| Listen-aloud for every answer | Supports low-literacy users |
| Answers only from a curated knowledge base | No fake documents, no made-up fees |
| Honest "I'm not sure" fallback with nearest suggestions | Trust is the product |
| Source links and a verified or unverified badge on every answer | Checkable and transparent |
| Persistent document checklist with progress | Citizens resume where they left off, with no account |
| WhatsApp share, print and office-locator link | Matches how information really travels |
| Anonymous feedback and aggregate stats | Shows which answers need review first |
| Installable PWA, offline-capable | Patchy connectivity in smaller towns |
| Right-to-left Urdu layout, keyboard navigation, dark mode, reduced-motion support | Accessible by default |
| Rate limiting, security headers, startup data validation, CI | Production hygiene |

## Services covered

| Service | Where the citizen goes |
|---|---|
| First-time CNIC | NADRA Registration Centre or Pak-ID |
| B-Form (Child Registration Certificate) | NADRA Registration Centre |
| Update CNIC after marriage (add husband's name) | NADRA Registration Centre |
| Domicile certificate | District administration |
| Birth certificate | Union Council |
| CNIC renewal, correction or replacement | NADRA Registration Centre or Pak-ID |
| Passport | Regional Passport Office |
| Driving licence | Provincial licensing authority |
| Marriage certificate (Nikah Nama and NADRA MRC) | Union Council and NADRA |

All answers are available in **English** and **Urdu script**.

## Architecture

```mermaid
flowchart TD
    A[Citizen types or speaks<br/>Urdu / Roman Urdu / English] --> B[Normalise text<br/>detect language]
    B --> C{Alias and typo matcher<br/>finds one clear service?}
    C -- Yes --> E[Fetch entry from<br/>knowledge base]
    C -- No --> D{Free LLM key<br/>configured?}
    D -- Yes --> F[LLM returns a service ID<br/>or NONE]
    D -- No --> G
    F -- ID --> E
    F -- NONE --> G[I'm not sure, please confirm<br/>with the office + nearest suggestions]
    E --> H[Return knowledge-base text verbatim<br/>office, documents, steps, mistakes,<br/>sources, verification status]
```

### The key design decision

The language model is used, optionally, as a **router and never as a writer**. It may only return the identifier of an existing entry. The text a citizen reads always comes word for word from `data/knowledge_base.json`, which a person has reviewed. If the model fails, times out or is not configured, the app falls back to an honest "not sure" instead of improvising. This is what makes the answers trustworthy enough for government services.

## Technology

Every component is free to use and free to run.

| Layer | Choice |
|---|---|
| Backend | Python 3.12, FastAPI, Pydantic, Uvicorn |
| Retrieval | Normalised alias matching with `difflib` fuzzy matching (standard library, no ML dependency) |
| Optional LLM router | Groq or Google Gemini free tiers |
| Data | Human-reviewed JSON with sources and verification metadata |
| Storage | SQLite for anonymous feedback only |
| Voice | Browser Web Speech API |
| Frontend | Dependency-free HTML, CSS and JavaScript, inline SVG icons, installable PWA |
| Quality | pytest (30 tests), GitHub Actions CI |
| Delivery | Docker (non-root, health-checked), Render blueprint |

## Project structure

```
sarkari-rehnuma/
├── app/
│   ├── main.py             FastAPI routes, rate limiting, security headers
│   ├── retrieval.py        Normalisation, typo-tolerant matching, KB validation
│   ├── llm_router.py       Optional free LLM routing (returns an ID only)
│   ├── storage.py          Anonymous feedback store
│   └── static/             Frontend, PWA manifest, service worker, icons
├── data/knowledge_base.json  Curated, source-linked answers (en + ur)
├── tests/                  Matching and API tests
├── .github/workflows/      Continuous integration
├── Dockerfile
├── render.yaml
└── requirements.txt
```

## Quick start

Requires Python 3.12 or newer.

**macOS and Linux**
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```

**Windows (PowerShell)**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```

Open **http://localhost:8000**. It works immediately with no keys. Run the tests with `pytest`.

### Optional: enable the free LLM router

1. Create a free key at [console.groq.com](https://console.groq.com) or [aistudio.google.com/apikey](https://aistudio.google.com/apikey).
2. Copy `.env.example` to `.env` and set `GROQ_API_KEY` or `GEMINI_API_KEY`, then export it before starting the server.
3. Visit `/api/health`. It reports `"llm_router": "groq"` (or `"gemini"`) when active.

### Configuration

| Variable | Default | Purpose |
|---|---|---|
| `GROQ_API_KEY` | none | Enables the Groq router |
| `GROQ_MODEL` | `llama-3.1-8b-instant` | Change if the model is retired |
| `GEMINI_API_KEY` | none | Used when no Groq key is set |
| `GEMINI_MODEL` | `gemini-2.0-flash` | Change if the model is retired |
| `RATE_LIMIT` | `30` | POST requests per IP per minute |
| `ALLOWED_ORIGINS` | none | Only needed if the frontend is on another domain |
| `DB_PATH` | system temp dir | Location of the feedback database |
| `PORT` | `8000` | Port used in Docker and on hosts |

## Deployment

**Render (free)**
1. Push the repository to GitHub.
2. In Render choose **New, Blueprint** and select the repository. `render.yaml` is read automatically.
3. Optionally add `GROQ_API_KEY` under Environment.
4. Free services sleep when idle, so open the URL once before a demo.

**Hugging Face Spaces (free):** create a Docker Space, upload the repository and set `PORT` to `7860`.

**Any Docker host**
```bash
docker build -t sarkari-rehnuma .
docker run -p 8000:8000 sarkari-rehnuma
```

## API reference

Interactive documentation is served at `/docs`.

| Endpoint | Purpose |
|---|---|
| `POST /api/chat` | Match a question. Body: `{"message": "...", "lang": "en" \| "ur"}`. Returns an answer or suggestions |
| `GET /api/services?lang=ur` | List services |
| `GET /api/services/{id}?lang=ur` | Full answer for one service |
| `POST /api/feedback` | Anonymous helpful or not helpful vote |
| `GET /api/stats` | Aggregate feedback counts |
| `GET /api/health` | Health check and router status |

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "mujhe domicile banwana hai"}'
```

## Knowledge governance

Trust depends on the data, so the knowledge base is treated as the most important file in the repository.

- Every entry carries its **sources**, a **verified** flag and a **last_verified** date. The interface shows the matching badge.
- On startup the app **validates** every entry and refuses to run if a field is missing or if the English and Urdu lists differ in length.
- To verify an entry, compare it with its official source, correct both languages, then set `"verified": true` and the date.
- To add a service, copy an existing entry, add aliases (Urdu script, Roman Urdu, common misspellings), add sources, and add a test.

> **Current status:** all entries are drafts and display "Not yet verified" until a reviewer completes the steps above. This is deliberate. The product says what it does and does not know.

## Safety, privacy and trust

1. **No generated answers.** Citizens see only reviewed text.
2. **Fail honestly.** Unknown or ambiguous questions receive "I'm not sure", never a best guess.
3. **Show the source and the freshness** of every answer.
4. **Always remind** citizens to confirm with the office, because rules vary by province and district.
5. **No accounts and no stored questions.** Server logs record only the match result and message length. Feedback records a service identifier and a yes or no.
6. **Abuse protection** through per-IP rate limiting and strict input validation.

## Impact

- **Time and money:** fewer repeat trips caused by a missing document.
- **Independence:** less reliance on agents and middlemen for basic information.
- **Inclusion:** reaches citizens who are not comfortable with English or official websites, through Urdu, voice and offline access.

## Roadmap

- [ ] Province-specific entries for Punjab, Sindh, KP, Balochistan and ICT
- [ ] Full Roman Urdu answers
- [ ] WhatsApp bot
- [ ] Reviewer admin panel for updating and verifying entries
- [ ] Scheduled checks that flag changed source pages
- [ ] Office locator with working hours

## Team

| Name | Role |
|---|---|
| Manahil Fatima | Add your role |
| Teammate | Add your role |

## Disclaimer

Sarkari Rehnuma is an independent project and **not an official government service**. It provides general guidance only. Requirements and fees change and vary by province, district and office. Always confirm with the relevant office before you travel or pay.

## License

Released under the [MIT License](LICENSE).

<div align="center">

Built for the **GovTech** track

</div>
