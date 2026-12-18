<div align="center">

# 🇵🇰 Sarkari Rehnuma | سرکاری رہنما

### Your government paperwork, explained in your own language.

Ask in **Urdu**, **Roman Urdu** or **English** and get the documents, steps, office and common mistakes for CNIC, B-Form, domicile and birth certificate. Every answer comes from a curated, source-linked knowledge base, never from a guess.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-ready-2496ED?logo=docker&logoColor=white)
![Languages](https://img.shields.io/badge/Languages-اردو%20%7C%20Roman%20Urdu%20%7C%20English-0b5d3b)
![Track](https://img.shields.io/badge/Hackathon%20Track-GovTech-f0b429)

[Live demo](#-live-demo) · [Quick start](#-quick-start) · [How it works](#-how-it-works) · [Deploy](#-deployment) · [API](#-api-reference) · [Roadmap](#-roadmap)

</div>

---

## 📌 The problem

Getting a CNIC, B-Form, domicile or birth certificate in Pakistan should be routine. For many people it is not:

- Information is **scattered** across websites, mostly in **English**, and often **outdated**.
- People make **multiple trips** to an office and are turned away for a missing document.
- Many pay **agents or middlemen** just to find out what is required.
- The people hurt most are **first-time applicants, elderly citizens, low-literacy families, and residents of smaller towns**.

## 💡 Our solution

**Sarkari Rehnuma** is an AI assistant that talks to citizens the way they talk.

> **Citizen:** mujhe domicile banwana hai
>
> **Sarkari Rehnuma:** replies with the **office to visit**, a **tick-off checklist of documents**, the **step-by-step process**, a **"mistakes to avoid" box**, the **official source links**, and a reminder to confirm with the office.

If it does not have a verified answer, it says so instead of guessing:

> *"I'm not sure, please confirm with the office."*
> *مجھے یقین نہیں، براہِ کرم دفتر سے تصدیق کر لیں۔*

## ✨ Features

| | Feature | Why it matters |
|---|---|---|
| 🗣️ | **Urdu, Roman Urdu and English input** | People type the way they speak, including common misspellings like "domical" or "shanakhti card". |
| 🔒 | **Answers only from a curated knowledge base** | Nothing is generated, so nothing can be invented: no fake documents, no made-up fees. |
| 🙋 | **Honest "I'm not sure" fallback** | Unknown or ambiguous questions are never guessed. The user is pointed to the office. |
| 🔗 | **Source links on every answer** | Citizens and reviewers can check where the information came from. |
| 🏷️ | **Verified / not-yet-verified badge** | The app is upfront about how fresh each entry is. |
| ✅ | **Interactive document checklist** | Citizens tick off what they have ready before leaving home. |
| ⚠️ | **Common mistakes highlighted** | Targets the exact reasons people get turned away. |
| 📱 | **Mobile-first, accessible UI** | Large tap targets, keyboard focus, dark mode, reduced-motion support, right-to-left Urdu with a Nastaliq font. |
| 🧠 | **Optional Claude routing** | With an API key, Claude helps match messy questions to the right entry. It only returns an ID and never writes the answer. |

## 🧭 How it works

```mermaid
flowchart TD
    A[Citizen types a question<br/>Urdu / Roman Urdu / English] --> B[Normalise text<br/>and detect language]
    B --> C{Alias matcher finds<br/>one clear service?}
    C -- Yes --> E[Fetch entry from<br/>knowledge base]
    C -- No --> D{ANTHROPIC_API_KEY set?}
    D -- Yes --> F[Claude picks a service ID<br/>or NONE]
    D -- No --> G
    F -- ID --> E
    F -- NONE --> G[Reply: I'm not sure,<br/>please confirm with the office]
    E --> H[Return answer verbatim:<br/>office, documents, steps,<br/>mistakes, sources, disclaimer]
```

**The key design decision:** the language model is used (optionally) as a *router*, not a *writer*. The text a citizen reads always comes word for word from a human-reviewed JSON file. That is what makes the answers trustworthy enough for government services.

## 🗂️ Services covered

| Service | Office |
|---|---|
| First-time CNIC (18+) | NADRA Registration Centre / Pak-ID |
| B-Form (Child Registration Certificate) | NADRA Registration Centre |
| Domicile certificate | District administration (Deputy Commissioner office) |
| Birth certificate | Union Council / local government |

> ⚠️ **Knowledge base status:** the current entries are a **draft** and show a "Not yet verified" badge. Each entry must be checked against its official source before real-world use. See [Verifying the knowledge base](#-verifying-the-knowledge-base).

## 🧱 Tech stack

| Layer | Choice |
|---|---|
| Backend | Python 3.12, FastAPI, Pydantic, Uvicorn |
| Retrieval | Normalised alias matching across Urdu script, Roman Urdu and English |
| Optional LLM | Anthropic Claude (router only) via HTTPS |
| Knowledge base | Human-reviewed JSON with sources and verification metadata |
| Frontend | Dependency-free HTML, CSS and JavaScript served by FastAPI |
| Testing | pytest |
| Deployment | Docker, Render blueprint |

## 📁 Project structure

```
sarkari-rehnuma/
├── app/
│   ├── main.py            # FastAPI app and routes
│   ├── retrieval.py       # Text normalisation, language detection, matching
│   ├── llm_router.py      # Optional Claude routing (returns an ID only)
│   └── static/
│       └── index.html     # Complete frontend
├── data/
│   └── knowledge_base.json  # Curated, source-linked answers (en + ur)
├── tests/
│   └── test_retrieval.py
├── Dockerfile
├── render.yaml            # One-click Render deploy
├── requirements.txt
└── .env.example
```

## 🚀 Quick start

**Requirements:** Python 3.12+ (Docker optional).

```bash
# 1. Clone
git clone https://github.com/MANAHILFATIMA177/sarkari-rehnuma.git
cd sarkari-rehnuma

# 2. Create a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install
pip install -r requirements.txt

# 4. Run
uvicorn app.main:app --reload
```

Open **http://localhost:8000**. It works immediately with no API key.

### Optional: enable Claude routing

```bash
cp .env.example .env
# edit .env and set ANTHROPIC_API_KEY=your_key
```

Then start the app with the variable loaded (for example `export ANTHROPIC_API_KEY=...` before `uvicorn`).

### Run the tests

```bash
pytest
```

## ⚙️ Configuration

| Variable | Required | Default | Purpose |
|---|---|---|---|
| `ANTHROPIC_API_KEY` | No | none | Enables Claude to route unclear questions to the right entry |
| `ANTHROPIC_MODEL` | No | `claude-haiku-4-5` | Model used for routing |
| `PORT` | No | `8000` | Port used inside Docker and on hosting platforms |

Never commit your `.env` file. It is already listed in `.gitignore`.

## 🔌 API reference

### `POST /api/chat`

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "mujhe domicile banwana hai"}'
```

| Field | Type | Notes |
|---|---|---|
| `message` | string, 1–500 chars | The citizen's question |
| `lang` | `"en"`, `"ur"` or omitted | Omit to auto-detect from the script used |

**Matched response**
```json
{
  "found": true,
  "lang": "en",
  "answer": {
    "service_id": "domicile",
    "title": "Domicile Certificate",
    "office": "District administration: ...",
    "documents": ["..."],
    "steps": ["..."],
    "mistakes": ["..."],
    "fee_note": "...",
    "sources": [{ "title": "...", "url": "..." }],
    "verified": false,
    "last_verified": null,
    "disclaimer": "..."
  }
}
```

**No verified answer**
```json
{
  "found": false,
  "lang": "en",
  "message": "I'm not sure, please confirm with the office. ...",
  "suggestions": [{ "id": "cnic_first_time", "title": "First-time CNIC (age 18+)" }]
}
```

### `GET /api/services?lang=ur`
Lists all supported services with titles in the requested language.

### `GET /api/health`
Returns `{"status": "ok", "services": 4}`. Used by hosting platforms as a health check.

## ☁️ Deployment

### Option 1: Render (free, recommended for hackathons)
1. Push this repo to GitHub.
2. On [render.com](https://render.com): **New → Blueprint** and select the repository.
3. Render reads `render.yaml`, builds the Docker image and gives you a public URL.
4. *(Optional)* Add `ANTHROPIC_API_KEY` under **Environment**.

> Free Render services sleep when idle, so open the URL once before your demo to wake it up.

### Option 2: Docker anywhere

```bash
docker build -t sarkari-rehnuma .
docker run -p 8000:8000 -e ANTHROPIC_API_KEY=your_key sarkari-rehnuma
```

This works on Railway, Fly.io, Hugging Face Spaces (Docker SDK), a VPS or any container host.

## ✅ Verifying the knowledge base

Trust is the product, so the knowledge base is the most important file in the repo.

For each entry in `data/knowledge_base.json`:

1. Open the official source listed under `sources`.
2. Compare every document, step and office against it.
3. Correct anything that differs, in **both** `en` and `ur`.
4. Set `"verified": true` and `"last_verified": "YYYY-MM-DD"`.

The UI then shows a green **Verified** badge with the date instead of the "not yet verified" warning.

### Adding a new service

1. Copy an existing entry in `data/knowledge_base.json` and give it a new `id`.
2. Fill in `title`, `office`, `documents`, `steps`, `mistakes` and `fee_note` in `en` and `ur`.
3. Add `aliases` in Urdu script, Roman Urdu and English, including common misspellings.
4. Add the official page(s) under `sources`.
5. Add a test in `tests/test_retrieval.py` and run `pytest`.

## 🛡️ Safety and trust principles

1. **No generated answers.** Citizens only see human-reviewed text.
2. **Fail honestly.** Unknown, ambiguous or out-of-scope questions get "I'm not sure" rather than a best guess.
3. **Show the source.** Every answer links to official pages.
4. **Show the freshness.** Each answer carries a verified status.
5. **Always remind.** Every answer ends with a reminder to confirm with the office, because rules differ by province and district.
6. **No personal data stored.** The app stores no accounts and does not save questions beyond short server logs.

## 🎯 Impact

- **Saves time and money** by cutting repeat trips caused by missing documents.
- **Reduces dependence on middlemen** by making requirements free and clear.
- **Improves access** for people who are not comfortable with English or official websites.

## 🛣️ Roadmap

- [ ] Province-specific entries (Punjab, Sindh, KP, Balochistan, ICT)
- [ ] Full Roman Urdu answers
- [ ] More services: passport, driving licence, marriage certificate, CNIC renewal and correction
- [ ] Voice input and spoken answers for low-literacy users
- [ ] WhatsApp bot
- [ ] Office locator with working hours
- [ ] Admin panel for reviewers to update and verify entries
- [ ] Scheduled checks that flag source pages that changed

## 👥 Team

| Name | Role |
|---|---|
| Manahil Fatima | _add your role_ |
| _teammate_ | _add your role_ |

## ⚖️ Disclaimer

Sarkari Rehnuma is an independent project and is **not an official government service**. It provides general guidance only. Requirements and fees change and vary by province, district and office, so always confirm with the relevant office before you travel or pay.

## 📄 License

Released under the MIT License. Add a `LICENSE` file to the repo root before publishing.

---

<div align="center">

Built for the **GovTech** track 🇵🇰

</div>
