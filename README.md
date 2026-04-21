# CastorBot — Castorama Bathroom Recommendation Chatbot

**CastorBot** is an AI-powered chatbot that helps Castorama customers choose bathroom products. It acts like a real sales advisor — asking about budget, room size, and style preferences before recommending products from the actual Castorama catalog.

> *"Ton conseiller salle de bain, disponible 24h/24"*

Built for the **ELIZA Project** — Epitech Montpellier B1 (B-AIA-210), April 2026.


## What It Does

- **Qualifies the customer need** — asks about budget, room size, style (moderne/classique/industriel), and project type before recommending anything
- **Recommends real products** — searches through 7,000+ Castorama bathroom products with actual prices and specifications
- **Cross-sells intelligently** — when recommending a shower screen, also suggests the matching profile, sealant, shower tray, and column
- **Answers technical questions** — 25 FAQ entries covering glass thickness, waterproofing, installation difficulty, and more
- **Speaks like a real advisor** — friendly, professional French (tutoiement), honest about limitations, redirects to a professional when needed


## Architecture

```
Discord User
    |
    v
Discord.js Bot <----------------------- Response
    |                                     ^
    v                                     |
FastAPI Backend                           |
    |                                     |
    +-- Store message in history          |
    +-- Build search query from history   |
    +-- Query ChromaDB -> Products + FAQ  |
    +-- Build prompt (system + products   |
    |    + FAQ + conversation history)    |
    +-- Send to Gemma 4 via Ollama -------+
```


## Tech Stack

| Component | Technology | Purpose |
|---|---|---|
| LLM | Gemma 4 via Ollama | Open-source model, runs locally |
| Vector Database | ChromaDB | Semantic search over products and FAQ |
| Embeddings | sentence-transformers | paraphrase-multilingual-MiniLM-L12-v2 (French) |
| Backend | FastAPI (Python) | REST API, RAG pipeline, conversation memory |
| Bot | Discord.js (JavaScript) | User interface on Discord |
| Landing Page | Next.js + TypeScript + Tailwind CSS | Marketing page on Vercel |
| Data Pipeline | Python + BeautifulSoup + pandas | Scraping, cleaning, enrichment |


## Project Structure

```
├── backend/
│   ├── main.py                 # FastAPI server
│   ├── embeddings.py           # Embed CSV data into ChromaDB
│   ├── rag.py                  # Query ChromaDB, build LLM prompt
│   ├── system_prompt.txt       # CastorBot persona and rules
│   └── requirements.txt
├── bot/
│   ├── index.js                # Discord.js bot
│   └── package.json
├── data/
│   ├── chromadb/               # ChromaDB storage (gitignored)
│   ├── products_cleaned.csv    # 7,036 products (gitignored)
│   ├── faq.csv                 # 25 FAQ entries (gitignored)
│   └── data_exploration.ipynb  # Data cleaning notebook
├── landing-page/               # Next.js project
├── docs/
│   └── REPORT.md               # Marketing strategy & ethical assessment
├── scraper.py                  # Castorama product scraper
├── .env.example                # Environment variables template
├── .gitignore
└── README.md
```


## Getting Started

### Prerequisites

- Python 3.11+
- Node.js 18+
- Ollama installed with Gemma 4 pulled (`ollama pull gemma3`)

### 1. Clone and configure

```bash
git clone git@github.com:EpitechBachelorPromo2028/B-AIA-210-MPL-2-1-eliza-4.git
cd B-AIA-210-MPL-2-1-eliza-4
cp .env.example .env
# Fill in your Discord token and channel ID in .env
```

### 2. Get the data files

The CSV files are shared via Google Sheets (gitignored). Download and place them in `data/`:
- `products_cleaned.csv` — 7,036 Castorama bathroom products
- `faq.csv` — 25 FAQ entries

### 3. Start Ollama

```bash
ollama serve
# In another terminal: ollama pull gemma3
```

### 4. Run the embedding script (first time only)

```bash
cd backend
pip install -r requirements.txt
python embeddings.py
```

This reads the CSV files and creates the ChromaDB database in `data/chromadb/`. Takes ~1-2 minutes. Only re-run when CSV files change.

### 5. Start the backend

```bash
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 6. Start the Discord bot

```bash
cd bot
npm install
node index.js
```

### 7. Start the landing page (optional)

```bash
cd landing-page
npm install
npm run dev
```


## Environment Variables

Copy `.env.example` to `.env` and fill in:

```env
# Discord
DISCORD_TOKEN=your_bot_token
DISCORD_CHANNEL_ID=your_channel_id

# Backend
BACKEND_URL=http://localhost:8000

# Ollama
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=gemma3

# ChromaDB
CHROMA_PATH=./data/chromadb
```


## Data Pipeline

The product data flows through 5 stages:

1. **Scraper** — Python script scrapes all 85 bathroom subcategories from Castorama.fr. Extracts product names, prices (via JSON-LD), specifications, descriptions, and images. Sequential requests with delays to avoid rate limiting.

2. **Cleaning** — Jupyter notebook explores and cleans the raw data. Removes duplicates, validates prices, analyzes category distribution.

3. **Manual Enrichment** — 25-35 demo products enriched with 5 manual columns: `style`, `installation_difficulty`, `description_vendeur`, `compatible_products`, `typical_customer_profile`. Written from real sales floor experience.

4. **FAQ** — 25 question/answer entries covering product choice, technical/installation, and budget planning. Based on 20 months of Castorama sales experience.

5. **Embedding** — All products and FAQ are embedded into ChromaDB using sentence-transformers (paraphrase-multilingual-MiniLM-L12-v2). The embedded database is what the bot searches at runtime.


## Demo Scenarios

### Scenario 1 — Small budget (600 euros, 6m2)
First-time buyer wants a modern shower on a tight budget. Bot qualifies, recommends entry-level products, cross-sells accessories, stays under budget.

### Scenario 2 — Full renovation (1,500 euros, 8m2)
Couple renovating, doesn't know where to start. Bot guides step by step: shower first, then furniture, then finishing touches. Suggests coordinated range.

### Scenario 3 — Technical questions (walk-in shower)
Informed customer with specific technical questions: glass thickness, minimum width, waterproofing, professional installation vs DIY.


## Ethics

CastorBot embeds ethical considerations by design:

- **Transparency** — Identifies as an AI assistant from the first message
- **Privacy** — No personal data collected, temporary conversation memory
- **Bias** — Recommends based on customer budget, not product margins
- **ELIZA Effect** — Redirects to a professional for complex technical decisions
- **Misinformation** — Only recommends verified catalog products
- **Dependency** — Encourages in-store visits, complements (not replaces) human advisors


## Business Impact

- **Target**: Castorama online visitors planning bathroom renovations (25-55 years old)
- **Pain point**: 50-100 customers/day per advisor, long wait times cause churn
- **ROI estimate**: 5 additional converted customers/day x 300 euros average basket = 1,500 euros/day additional revenue per store


## Git Workflow

- `main` — Production (stable releases)
- `develop` — Integration branch (PRs target here)
- `feature/xxx` — Feature branches

Conventional Commits format. PR template in `.github/pull_request_template.md`.


## Team

| Name | Role | Responsibilities |
|---|---|---|
| **Pornraksa Suksawaeng** | Product Owner and Data Lead | Scraper, data pipeline, FAQ, system prompt, business strategy, ethics. 20 months at Castorama (bathroom department). |
| **Leo Bellard** | Discord Bot and Frontend | Discord.js bot, ChromaDB embeddings, Next.js landing page, Vercel deployment. |
| **Mathis Monnin** | Backend and RAG Pipeline | FastAPI, Ollama integration, RAG retrieval, conversation memory, Railway/Render deployment. |


## License

This project was built for educational purposes as part of the ELIZA project at Epitech Montpellier.

*Epitech Montpellier — B1 Fulmen — April 2026*