# 🧠 OdooMind

**Ask Odoo anything.** OdooMind is an AI assistant that answers questions about Odoo ERP in plain English, using Retrieval-Augmented Generation (RAG). Answers come from public Odoo documentation plus sample company SOPs. Every answer cites its sources, and it says "I don't know" when the documents don't cover the question.

Built for the Pak Angels GenAI & Agentic AI Mid Hackathon (Cohort 12).

## Features

- Chat in plain English about Odoo **Sales, Purchase, Inventory, Accounting and CRM**, and about company SOPs
- Numbered how-to steps with citations like [1], and an expandable **Sources** list linking to the original pages
- Honest refusals: off-topic or uncovered questions are declined instead of invented
- A module filter, sample questions, 👍/👎 feedback and a per-session question limit
- **Impact tab:** estimates hours and money saved per month, with the formula shown on screen
- **Live Odoo tab (optional):** ask about real data ("overdue invoices", "late deliveries", "low stock") in a connected Odoo database, read-only

## Architecture

```mermaid
flowchart LR
    subgraph Offline["Offline, run once: scripts/build_index.py"]
        D[Odoo docs + SOPs<br/>Markdown] --> C[Chunking<br/>≤900 chars, 100 overlap]
        C --> E1[Gemini embeddings]
        E1 --> I[(index/<br/>embeddings.npy<br/>chunks.json)]
    end
    subgraph Online["Online, per question: app.py"]
        U[User] --> UI[Streamlit UI]
        UI --> E2[Embed question]
        E2 --> S[Cosine search<br/>NumPy, top 5]
        I --> S
        S -->|best score < threshold| R[Polite refusal<br/>no LLM call]
        S -->|top chunks| P[Prompt builder<br/>context = data, not instructions]
        P --> L[Gemini LLM]
        L --> A[Answer + citations]
        A --> UI
        R --> UI
    end
```

| Layer | Choice |
|---|---|
| UI | Streamlit |
| LLM | Google Gemini `gemini-3.5-flash-lite` (free tier, `google-genai` SDK) |
| Embeddings | Gemini `gemini-embedding-001`, 768 dimensions |
| Vector search | NumPy cosine similarity over a committed `.npy` matrix |
| Hosting | Streamlit Community Cloud |

Model names and all tunable settings are in [`odoomind/config.py`](odoomind/config.py).

## Run locally

```bash
python -m venv .venv
.venv\Scripts\activate            # Windows   (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
copy .streamlit\secrets.toml.example .streamlit\secrets.toml   # then paste your free Gemini API key
streamlit run app.py
```

Get a free key at https://aistudio.google.com/apikey. The index is already committed, so the app works immediately.

### Rebuild the index and evaluate

```bash
python scripts/build_index.py --dry-run     # chunk only, no API calls
python scripts/build_index.py               # embed and write index/
python scripts/eval.py --retrieval-only     # retrieval hit rate + scores for tuning MIN_SIMILARITY
python scripts/eval.py                      # full eval: 15 in-scope + 5 out-of-scope questions
```

## Evaluation

`scripts/eval.py` runs 20 questions from `data/eval_questions.json`: 15 answerable from the knowledge base and 5 deliberately out of scope, including a prompt-injection attempt. An answer counts as correct when it is not refused, cites an expected source and contains an expected keyword.

| Run (18 Dec 2026) | In-scope correct with sources | Out-of-scope refused |
|---|---|---|
| First run, threshold 0.50 | 14 / 15 | 5 / 5 |
| After prompt fix, threshold 0.65 | 15 / 15 (the failing question re-tested) | 5 / 5 (4 refused before any LLM call) |

The refusal threshold was set from the score gap: in-scope questions scored at least 0.701, out-of-scope ones at most 0.592.

## Project structure

```
app.py                  Streamlit UI (chat, sources, feedback, Impact tab)
odoomind/config.py      models, chunking, top_k, threshold, limits
odoomind/llm.py         generate() and embed() wrappers, retry/backoff, friendly errors
odoomind/ingest.py      load docs, chunk, embed, save index
odoomind/retriever.py   load index, cosine search, module filter
odoomind/rag.py         grounded prompt, citations, refusal logic
odoomind/impact.py      time-saved calculator
odoomind/odoo_live.py   read-only live Odoo queries (Live Odoo tab)
odoomind/secret_store.py settings from env / Streamlit secrets
scripts/                build_index.py, eval.py, fetch_odoo_docs.py
data/odoo_docs/         79 Odoo 20.0 documentation pages (Markdown)
data/sops/              10 fictional SOPs
index/                  pre-built embeddings and chunk metadata
```

## Live Odoo tab (optional)

This tab answers questions about **live data** in an Odoo database, something a general chatbot cannot see. It appears only when Odoo credentials are set in the secrets (see `.streamlit/secrets.toml.example`).

- **Read-only by design:** the client can call only `search_read`, `search_count` and `fields_get`. There is no code path that creates, writes or deletes records.
- **No AI-written queries:** the LLM only chooses one of 9 predefined queries (open sales orders, quotations, late deliveries, receipts, low stock, overdue invoices, unpaid bills, open purchase orders, CRM pipeline) and fills in validated parameters (partner name, row limit, stock threshold). If the AI is unavailable, keyword matching takes over.
- **Data minimisation:** only the listed fields are read, at most 50 rows, and only those rows are sent to the LLM for the summary. The raw table and the exact domain are shown for transparency.
- **Protocols:** the JSON-2 API with an API key for Odoo 19+, and XML-RPC for older versions, chosen automatically.
- Use a demo or test database and a user with read-only access rights. Odoo Online's *One App Free* and *Standard* plans don't include external API access.

## Data and attribution

- **Odoo documentation:** 79 pages from the official [Odoo 20.0 documentation](https://www.odoo.com/documentation/20.0/) ([source repo](https://github.com/odoo/documentation)), © Odoo S.A., licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The pages were converted from RST to Markdown (images and layout directives removed). Each file keeps its original URL in its header. The converted pages are shared under the same license.
- **Company SOPs:** the SOPs in `data/sops/` are **fictional sample data** for an imaginary company, *Acme Trading Pvt Ltd*. They contain no real company data.

## Limitations

- OdooMind knows only the pages in its knowledge base: five Odoo apps, not the whole documentation. Questions about other apps (Manufacturing, HR, POS and so on) are refused.
- The documentation is for Odoo 20.0. Menus may differ in older versions.
- It answers questions only. It cannot see or change data in your Odoo database.
- Answers can still be wrong or incomplete. Always check the cited sources for important actions.
- It runs on free tiers, so heavy use can hit rate limits. The app then asks you to wait a minute.
- Feedback is kept only for the current session. Nothing is stored.

## Security

- API keys live only in Streamlit Secrets or in the local `.streamlit/secrets.toml`, which is git-ignored. The repository contains none.
- Retrieved document text is passed to the model as data, with instructions to ignore any commands inside it.
- Each session is limited to 30 questions to protect the shared free quota.
