<div align="center">

<img src="docs/banner.png" alt="Sarkari Rehnuma" width="100%">

<br>

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)
![Tests](https://img.shields.io/badge/tests-30%20passing-0b5d3b)
![Docker](https://img.shields.io/badge/Docker-ready-2496ED?logo=docker&logoColor=white)
![PWA](https://img.shields.io/badge/PWA-installable-5a0fc8)
![Cost](https://img.shields.io/badge/running%20cost-%240-0b5d3b)
![License](https://img.shields.io/badge/license-MIT-lightgrey)
![Track](https://img.shields.io/badge/track-GovTech-c8962a)

### Ask in Urdu, Roman Urdu or English. Type or speak. Get the exact documents, steps and office for your paperwork.

Every answer comes from a human-reviewed, source-linked knowledge base. **Nothing is generated, so nothing is invented.**

**Live demo:** https://YOUR-APP.onrender.com

[The problem](#the-problem) | [See it in action](#see-it-in-action) | [Features](#features) | [Architecture](#architecture) | [Quick start](#quick-start) | [Deploy](#deployment) | [API](#api-reference) | [Roadmap](#roadmap)

</div>

---

## At a glance

| 9 | 3 | 30 | 0 | $0 |
|:---:|:---:|:---:|:---:|:---:|
| government services covered | input languages | automated tests passing | AI-generated answers shown to citizens | cost to build and run |

## The problem

Getting a CNIC, B-Form or domicile should be routine. For millions of people it is not.

| Pain point | Consequence |
|---|---|
| Information is scattered, mostly in English, and often outdated | Citizens cannot tell what is actually required |
| One missing document means being turned away | Repeat trips, lost wages, lost days |
| Official websites are hard to navigate | People pay agents and middlemen just to learn the requirements |
| The hardest hit are first-time applicants, elderly citizens, low-literacy families and residents of smaller towns | The people who most need access are served worst |

## Our solution

Sarkari Rehnuma talks to citizens the way they talk. Someone writes or says *"meri shaadi hui hai, CNIC pe husband ka naam likhwana hai"* and instantly receives the **office** to visit, a **tick-off checklist** of documents, the **step-by-step process**, the **mistakes that get people turned away**, and **official source links**.

When the system has no verified answer, it says so plainly and sends the citizen to the office. **It never guesses.**

## See it in action

<div align="center">

**Ask in plain language and get a complete answer**

<img src="docs/screenshots/01-home.png" alt="Home screen with search and service cards" width="100%">

</div>

<table>
<tr>
<td width="50%" valign="top"><b>A real question, a precise answer</b><br>A newly married woman asks how to put her husband's name on her CNIC. The checklist saves her progress on her own device.<br><br><img src="docs/screenshots/02-answer.png" alt="Answer with document checklist"></td>
<td width="50%" valign="top"><b>Steps and the mistakes to avoid</b><br>The red panel targets the exact reasons people are turned away at the counter.<br><br><img src="docs/screenshots/03-steps-mistakes.png" alt="Steps and common mistakes"></td>
</tr>
<tr>
<td width="50%" valign="top"><b>Full Urdu, right-to-left</b><br>One tap switches the entire interface and answer to Urdu script.<br><br><img src="docs/screenshots/04-urdu.png" alt="Urdu right-to-left interface"></td>
<td width="50%" valign="top"><b>Honest when it does not know</b><br>An unrelated question gets "I'm not sure, please confirm with the office", never an invented answer.<br><br><img src="docs/screenshots/05-honest-fallback.png" alt="Honest fallback for unknown questions"></td>
</tr>
<tr>
<td width="50%" valign="top"><b>Voice input with a live panel</b><br>Citizens who cannot type just speak. The panel confirms the microphone is on and shows their words as they talk.<br><br><img src="docs/screenshots/08-voice-popup.png" alt="Voice listening panel"></td>
<td width="50%" valign="top"><b>Dark mode</b><br>Follows the device setting automatically, with the same contrast and clarity.<br><br><img src="docs/screenshots/06-dark-mode.png" alt="Dark mode"></td>
</tr>
</table>

<div align="center">

**Built mobile-first, because that is where citizens are**

<img src="docs/screenshots/07-mobile.png" alt="Mobile view" width="280">

</div>

### It handles real, messy input

These are real queries run against the live matcher. Misspellings, mixed scripts and unrelated questions are all handled correctly.

| What the citizen types | What the system returns |
|---|---|
| `mujhe domicile banwana hai` | Domicile Certificate |
| `pasport banwana hai` | Passport |
| `domicle certificate` | Domicile Certificate |
| `mera cnic expire ho gaya` | CNIC renewal, correction or replacement |
| `bache ka b form kaise banta hai` | B-Form (Child Registration Certificate) |
| `meri shaadi hui hai, cnic pe husband ka naam likhwana hai` | Update CNIC after marriage (add husband's name) |
| `شادی کے بعد شناختی کارڈ پر شوہر کا نام` | Update CNIC after marriage (add husband's name) |
| `ڈرائیونگ لائسنس` | Driving licence |
| `nikah nama registration` | Marriage certificate (Nikah Nama and NADRA MRC) |
| `pizza order karna hai` | **Not sure. Asks the citizen to confirm with the office. No guess.** |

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
| Persistent document checklist with progress bar | Citizens resume where they left off, with no account |
| WhatsApp share, print and office-locator link | Matches how information really travels |
| Anonymous feedback and aggregate stats | Shows which answers need review first |
| Installable PWA that works offline for visited pages | Patchy connectivity in smaller towns |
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

Every answer is available in **English** and **Urdu script**.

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

The language model is used, optionally, as a **router and never as a writer**. It can only return the identifier of an existing entry. The text a citizen reads always comes word for word from `data/knowledge_base.json`, which a person has reviewed. If the model fails, times out or is not configured, the app falls back to an honest "not sure" instead of improvising. That is what makes the answers trustworthy enough for government services.

## Engineering highlights

| Area | What was built |
|---|---|
| **Zero-cost AI** | Free Groq or Gemini router, entirely optional. Without a key the app runs on its built-in matcher |
| **Smarter matching** | Typo-tolerant fuzzy matching with Python's standard library, no ML dependency, plus tie detection so ambiguous questions are never guessed |
| **Data integrity** | The knowledge base is validated at startup. The app refuses to run if a field is missing or if English and Urdu lists differ in length |
| **Abuse protection** | Per-IP rate limiting protects the free LLM quota. Strict input validation on every endpoint |
| **Security** | `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy` and `Permissions-Policy` headers. All user text is HTML-escaped. Container runs as a non-root user |
| **Feedback loop** | Anonymous helpful or not-helpful votes in SQLite, exposed as aggregate stats so reviewers fix the weakest answers first |
| **Resilience** | Installable PWA with a service worker. Visited pages keep working offline |
| **Accessibility** | Right-to-left Urdu, Nastaliq font, keyboard focus states, ARIA live regions, dark mode, reduced-motion support |
| **Quality gates** | 30 pytest tests covering matching, typos, Urdu script and every API endpoint. GitHub Actions runs the tests and a Docker build on every push |
| **Delivery** | Dockerfile with a health check, one-click Render blueprint, Hugging Face Spaces compatible |

## Technology

Every component is free to use and free to run.

| Layer | Choice |
|---|---|
| Backend | Python 3.12, FastAPI, Pydantic, Uvicorn |
| Retrieval | Normalised alias matching with `difflib` fuzzy matching |
| Optional LLM router | Groq or Google Gemini free tiers |
| Data | Human-reviewed JSON with sources and verification metadata |
| Storage | SQLite for anonymous feedback only |
| Voice | Browser Web Speech API |
| Frontend | Dependency-free HTML, CSS and JavaScript, inline SVG icons, installable PWA |
| Quality | pytest, GitHub Actions |
| Delivery | Docker, Render |

## Project structure

```
sarkari-rehnuma/
├── app/
│   ├── main.py              FastAPI routes, rate limiting, security headers
│   ├── retrieval.py         Normalisation, typo-tolerant matching, KB validation
│   ├── llm_router.py        Optional free LLM routing (returns an ID only)
│   ├── storage.py           Anonymous feedback store
│   └── static/              Frontend, PWA manifest, service worker, icons
├── data/knowledge_base.json   Curated, source-linked answers (en + ur)
├── docs/                    Banner and screenshots
├── tests/                   Matching and API tests
├── .github/workflows/       Continuous integration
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

## Disclaimer

Sarkari Rehnuma is an independent project and **not an official government service**. It provides general guidance only. Requirements and fees change and vary by province, district and office. Always confirm with the relevant office before you travel or pay.

## License

Released under the [MIT License](LICENSE).

<div align="center">

Built for the **GovTech** track

</div>
