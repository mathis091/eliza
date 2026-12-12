<div align="center">

<img src="landing-page/public/CastorBot-Logo.png" alt="CastorBot logo" width="320">

# CastorBot

**A retrieval-augmented chatbot that advises Castorama customers on bathroom products, available on Discord and on a web landing page.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-FF6F61?style=for-the-badge)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Discord.js](https://img.shields.io/badge/Discord.js-5865F2?style=for-the-badge&logo=discord&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)

</div>

---

## Overview

**CastorBot** is the team's take on the Epitech **ELIZA** project: build a modern conversational agent for a real business use case. It acts as a bathroom sales advisor for Castorama. It answers in French, works out what the customer is looking for (product type, size, color, style, shape), retrieves matching products and FAQ entries from a vector database, and passes that context to an LLM running locally through Ollama.

The project covers the whole pipeline:

1. **Data collection**: a scraper collects the Castorama bathroom catalog (83 category pages).
2. **Data exploration and cleaning**: a Jupyter notebook analyzes the data and exports a clean dataset of **7,036 products across 77 categories**.
3. **Embeddings**: products and FAQ entries are embedded with `sentence-transformers` and stored in **ChromaDB**.
4. **RAG backend**: a **FastAPI** service extracts the user's needs, queries ChromaDB and calls an Ollama model.
5. **Interfaces**: a **Discord bot** (one private thread per user) and a **Next.js landing page** with a live chat demo.

> *"Ton conseiller salle de bain, disponible 24h/24"*

## Features

- **Need extraction**: a dedicated LLM call turns each message into structured JSON (`product_type` plus `width`, `height`, `color`, `style`, `shape` constraints), using the previous state as context.
- **Conversation state**: constraints build up across messages and reset when the customer switches to another product type (for example from a shower screen to a mirror).
- **Semantic search**: the state-based query runs against a `products` collection and the raw message against a `faq` collection in ChromaDB.
- **RAG prompting**: retrieved products (name, category, price, specifications) and FAQ answers are injected into the CastorBot system prompt.
- **Local LLM**: answers are generated through the Ollama `/api/chat` endpoint, with the model set by environment variables.
- **Discord integration**: the `/chat` slash command opens a private thread (`Chat - <username>`); every message in that thread is forwarded to the backend.
- **Web demo**: the Next.js landing page presents the product (pain points, solution, audience, business goals, value chain, KPIs, ethics) and includes a chat widget wired to the backend.
- **Catalog scraper**: sequential requests with delays, JSON-LD price extraction, deduplication and regular progress saves.

## Architecture

```
  Discord user                      Web visitor
       |                                 |
       v                                 v
  Discord.js bot  (/chat -> thread)   Next.js landing page (Chat widget)
       |                                 |
       +---------- POST /chat -----------+
                       |
                       v
               FastAPI backend (backend/main.py)
                       |
        1. extract_product_info()  -> Ollama (extraction model, JSON output)
        2. update_state()          -> product type + constraints
        3. retrieve_products()     -> ChromaDB "products"
           retrieve_faq()          -> ChromaDB "faq"
        4. build_system_prompt()   -> persona + client context + RAG context
        5. ask_llm()               -> Ollama (chat model)
                       |
                       v
                 { "response": "..." }
```

## Tech Stack

| Layer | Technology | Where |
|---|---|---|
| LLM runtime | [Ollama](https://ollama.com) (`/api/chat`) | `backend/llm.py`, `backend/extractor.py` |
| Vector database | ChromaDB (persistent client) | `backend/rag.py`, `backend/embeddings.py` |
| Embeddings | sentence-transformers (model set by `EMBEDDING_MODEL`) | `backend/embeddings.py`, `backend/rag.py` |
| API | FastAPI, Pydantic, httpx, CORS middleware | `backend/main.py` |
| Chat bot | Node.js, discord.js v14, axios, dotenv | `bot/src/` |
| Landing page | Next.js 16, React 19, TypeScript, Tailwind CSS 4 | `landing-page/` |
| Data | requests, BeautifulSoup, pandas, matplotlib, seaborn, Jupyter | `scraper.py`, `data/data_exploration.ipynb` |

## Project Structure

```
.
├── backend/
│   ├── main.py               # FastAPI app: GET / (health) and POST /chat
│   ├── llm.py                # System prompt, conversation state, Ollama chat call
│   ├── extractor.py          # LLM-based extraction of product type and constraints
│   ├── rag.py                # ChromaDB retrieval + RAG context formatting
│   └── embeddings.py         # Indexes products and FAQ CSVs into ChromaDB
├── bot/
│   ├── package.json
│   └── src/
│       ├── index.js          # Discord client, /chat handler, private threads
│       ├── handler.js        # Forwards messages to the backend
│       ├── deploy-commands.js# Registers the /chat slash command on a guild
│       └── config.js         # Reads environment variables
├── landing-page/             # Next.js app (sections + Chat component)
│   ├── app/
│   ├── components/
│   └── public/
├── data/
│   └── data_exploration.ipynb# Exploration, cleaning and export of the catalog
├── docs/
│   ├── REPORT.md             # Marketing strategy and ethical impact assessment
│   └── assets/               # README screenshots
├── scraper.py                # Castorama bathroom catalog scraper
├── requirements.txt          # Python dependencies (data / notebook)
├── .env.example              # Environment variables template
└── .github/pull_request_template.md
```

> CSV files and the ChromaDB folder (`data/*.csv`, `data/chromadb/`) are gitignored: generate them with the scraper and the notebook, or get them from the team.

## Getting Started

### Prerequisites

- Python 3.11+
- Node.js 18+ and npm
- [Ollama](https://ollama.com) installed and running, with the models you configure pulled
- A Discord application and bot token (only for the Discord bot)

### 1. Clone and configure

```bash
git clone https://github.com/mathis091/eliza.git
cd eliza
cp .env.example .env
```

Edit `.env` at the repository root:

```env
# Discord
DISCORD_TOKEN=your_bot_token
DISCORD_CLIENT_ID=your_application_id
DISCORD_GUILD_ID=your_server_id
DISCORD_CHANNEL_ID=your_channel_id

# Backend (used by the bot)
BACKEND_URL=http://localhost:8000

# Ollama
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=gemma4                 # chat model
OLLAMA_EXTRACT_MODEL=your_model     # model used for JSON extraction

# Embeddings / ChromaDB
CHROMA_PATH=./data/chromadb
EMBEDDING_MODEL=all-MiniLM-L6-v2
PRODUCTS_CSV=data/products_cleaned.csv
FAQ_CSV=data/faq.csv
```

`DISCORD_CLIENT_ID`, `DISCORD_GUILD_ID` and `OLLAMA_EXTRACT_MODEL` are read by the code but are not in `.env.example`, so add them yourself. The paths are relative, so **run the Python commands from the repository root**.

### 2. Install the Python dependencies

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install fastapi uvicorn chromadb sentence-transformers python-dotenv
```

`requirements.txt` covers the scraper and the notebook. The backend packages are installed separately because `backend/requirements.txt` is currently empty.

### 3. Build the dataset (optional if you already have the CSVs)

```bash
python scraper.py                  # writes data/products_raw.csv and data/scraper_log.txt
jupyter notebook data/data_exploration.ipynb   # cleans and exports products_cleaned.csv
```

Put `products_cleaned.csv` and `faq.csv` (columns `question`, `answer`) in `data/`.

### 4. Index the data into ChromaDB

```bash
python backend/embeddings.py
```

This creates the `products` and `faq` collections in `CHROMA_PATH`. It also downloads the embedding model. Run it before the backend, because `rag.py` loads the model in offline mode.

### 5. Start Ollama and the backend

```bash
ollama serve
ollama pull gemma4                 # and the extraction model you configured
```

```bash
uvicorn main:app --app-dir backend --reload --host 0.0.0.0 --port 8000
```

### 6. Start the Discord bot

```bash
cd bot
npm install
node src/deploy-commands.js        # registers /chat on your guild (once)
node src/index.js
```

### 7. Start the landing page (optional)

```bash
cd landing-page
npm install
npm install lucide-react           # used by the Chat component, not listed in package.json yet
npm run dev
```

Open http://localhost:3000. The chat widget calls `NEXT_PUBLIC_API_URL` (default `http://localhost:8000`). The backend CORS settings allow `localhost:3000` and `127.0.0.1:3000`.

## Usage

**Health check**

```bash
curl http://localhost:8000/
# {"status": "castorbot backend is running"}
```

**Chat with the API**

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Je cherche une paroi de douche italienne de 120 cm", "user_id": "demo"}'
# {"response": "..."}
```

An empty message returns `400 Message cannot be empty`.

**On Discord**

1. Type `/chat` in the configured channel.
2. The bot creates (or reopens) your private thread `Chat - <username>`.
3. Write your messages there, and CastorBot replies in the thread.

## Screenshots

### Landing page

| Hero | Solution |
|---|---|
| ![Landing page hero](docs/assets/landing-hero.png) | ![Solution section](docs/assets/landing-solution.png) |

| Live chat demo | KPIs |
|---|---|
| ![Chat demo section](docs/assets/landing-demo.png) | ![KPIs section](docs/assets/landing-kpis.png) |

### Data exploration (`data/data_exploration.ipynb`)

| Products per category | Price distribution |
|---|---|
| ![Category distribution](docs/assets/category-distribution.png) | ![Price distribution](docs/assets/price-distribution.png) |

![Top brands and ratings](docs/assets/brands-ratings.png)

## Dataset at a Glance

Figures from the exploration notebook:

- 7,041 products scraped, **7,036 kept** after cleaning (promo banners and items without a price removed)
- **77 categories**, led by vanity units (991), shower trays (539) and shower doors (457)
- Prices from 1.19 EUR to 3,099 EUR (median around 224 EUR)
- About 17% of products on promotion, 46% with customer ratings

## Ethics and Business Report

[`docs/REPORT.md`](docs/REPORT.md) (in French) covers the marketing strategy (target audience, pain points, business goals, value chain, KPIs) and the ethical impact assessment (transparency, privacy, bias, the ELIZA effect, misinformation, dependency).

## Git Workflow

- `main`: stable releases
- `develop`: integration branch (default, PRs target it)
- `feature/*`, `docs/*`: work branches

Commits follow the Conventional Commits format. A PR template is available in `.github/pull_request_template.md`.

## Team

| Member | GitHub / git author | Main contributions |
|---|---|---|
| Pornraksa Suksawaeng | `PornraksaSuksawaengEpitech` | Project setup, scraper, data exploration notebook, report |
| Leo Bellard | `Leo bellard` | Discord bot, ChromaDB embeddings, Next.js landing page |
| Mathis Monnin | [`mathis091`](https://github.com/mathis091) | FastAPI backend, Ollama integration, RAG retrieval, product info extraction |

## Context

This is a school project built in April 2026 at **Epitech Montpellier** (Bachelor, promo 2028) for the second-year AI module **B-AIA-210 "ELIZA"**. It was made for educational purposes. CastorBot is not an official Castorama product, and the catalog data was collected only for this project.
