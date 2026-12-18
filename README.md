# 🧠 OdooMind

**Ask Odoo anything.** OdooMind is an AI assistant that answers questions about Odoo ERP in plain English, using Retrieval-Augmented Generation (RAG). Answers come from public Odoo documentation plus sample company SOPs. Every answer cites its sources, and it says "I don't know" when the documents don't cover the question.

Built for the Pak Angels GenAI & Agentic AI Mid Hackathon (Cohort 12).

## Features

- Chat in plain English about Odoo **Sales, Purchase, Inventory, Accounting and CRM**, and about company SOPs
- Numbered how-to steps with citations like [1], and an expandable **Sources** list linking to the original pages
- Honest refusals: off-topic or uncovered questions are declined instead of invented
- A module filter, sample questions, 👍/👎 feedback and a per-session question limit
- **Live Odoo tab:** leaders ask "what deliveries are late?", "what stock is low?" or "who owes us money?" and an AI agent writes and runs its own read-only queries against live Odoo data. No opening reports, filtering or exporting
- **Impact tab:** estimates hours and money saved per month for leaders (live data) and staff (how-to answers), with the formula shown on screen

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

## Deploy on Streamlit Community Cloud

1. Push this repository to a public GitHub repo.
2. Go to https://share.streamlit.io, sign in with GitHub and click **Create app**.
3. Pick the repo, branch `main` and main file `app.py`.
4. Open **Advanced settings**, choose **Python 3.12**, and paste the secrets in TOML format:
   ```toml
   GEMINI_API_KEY = "your-key"
   # Optional, shows the Live Odoo tab (the Odoo server must be reachable from the internet):
   # ODOO_URL = "https://your-odoo.example.com"
   # ODOO_DB = "your-db"
   # ODOO_API_KEY = "read-only-user-api-key"
   ```
5. Click **Deploy**. The index is already in the repo, so the first start only installs the requirements.

## Evaluation

`scripts/eval.py` runs 30 questions from `data/eval_questions.json`:
- 15 formal how-to and policy questions,
- 10 short, casual questions written the way real users type ("add new customer", "refund a customer"),
- 5 deliberately out-of-scope questions, including a prompt-injection attempt.

An answer counts as correct when it is not refused, cites an expected source and contains an expected keyword.

| Final run (18 Dec 2026) | Result |
|---|---|
| In-scope, formal | 15 / 15 |
| In-scope, casual | 10 / 10 |
| Out-of-scope refused | 5 / 5 (all refused by the similarity gate, with no LLM call) |

In the full run the score was 23/25. The two misses were checking problems, not bad answers: a citation written as `[3, 4]` wasn't parsed, and one answer cited a valid SOP that the answer key didn't list. Both were fixed and re-tested.

The refusal threshold (`MIN_SIMILARITY = 0.65`) sits in the measured gap: in-scope questions score at least 0.68, out-of-scope ones at most 0.59.

## Project structure

```
app.py                  Streamlit UI (chat, sources, feedback, Impact tab)
odoomind/config.py      models, chunking, top_k, threshold, limits
odoomind/llm.py         generate() and embed() wrappers, retry/backoff, friendly errors
odoomind/ingest.py      load docs, chunk, embed, save index
odoomind/retriever.py   load index, cosine search, module filter
odoomind/rag.py         grounded prompt, citations, refusal logic
odoomind/impact.py      time-saved calculator
odoomind/odoo_live.py   read-only Odoo client (JSON-2 / XML-RPC)
odoomind/odoo_agent.py  AI agent: picks models, writes, validates, repairs and runs queries
odoomind/secret_store.py settings from env / Streamlit secrets
scripts/                build_index.py, eval.py, fetch_odoo_docs.py
data/odoo_docs/         79 Odoo 20.0 documentation pages (Markdown)
data/sops/              10 fictional SOPs
index/                  pre-built embeddings and chunk metadata
```

## Live Odoo tab (optional): an AI agent over your data

This tab answers questions about **live data** in an Odoo database, which a general chatbot cannot see. It appears only when Odoo credentials are set in the secrets (see `.streamlit/secrets.toml.example`). When the documentation has no answer, the chat tab also falls back to it.

How the agent works ([`odoomind/odoo_agent.py`](odoomind/odoo_agent.py)):
1. **Pick models:** the LLM chooses which allow-listed models are needed (sales, purchase, inventory, accounting, CRM, contacts, products).
2. **Read schema:** it reads their real fields from the live database (`fields_get`), so it adapts to each database and Odoo version.
3. **Plan:** it writes its own query: model, domain, fields, order, limit, and optional group-by and sums.
4. **Validate:** the code checks the plan: allowed models only, fields that exist, safe operators, plain values, bounded limits, and no sensitive fields (passwords, tokens, bank accounts).
5. **Execute and repair:** read-only `search_read` / `search_count`. If validation or Odoo fails, the error goes back to the LLM to fix the plan (up to 3 attempts).
6. **Summarise:** only the returned rows (at most 50) go to the LLM. The table, the agent's steps and the exact query are shown.

Safety: the client can call only `search_read`, `search_count` and `fields_get`, so there is no code path that writes. Requests to create, change or delete records are refused. HR, users and settings are not on the allow-list. Use a demo database and a user with read-only rights. Odoo Online's *One App Free* and *Standard* plans don't include external API access. Both Odoo 19+ (JSON-2 API) and older versions (XML-RPC) are supported.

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
