# OdooMind: Architecture

## High-level view (simple enough to redraw on a slide)

```mermaid
flowchart LR
    U([User]) --> UI[Streamlit app]
    UI --> RAG[Ask OdooMind<br/>RAG over docs + SOPs]
    UI --> AG[Live Odoo<br/>AI agent]
    RAG --> IDX[(Pre-built<br/>vector index)]
    RAG --> LLM{{Gemini LLM}}
    AG --> LLM
    AG --> ODOO[(Odoo database<br/>read-only)]
    LLM --> ANS[Answer + sources / table]
    ANS --> UI
```

Slide version, as five boxes: **User → Streamlit → (Docs search | Odoo agent) → Gemini → Answer with sources**

## 1. Offline flow: building the knowledge base (run once)

```mermaid
flowchart LR
    A[Odoo 20 docs<br/>RST from GitHub] --> B[fetch_odoo_docs.py<br/>RST to Markdown + URL header]
    S[Sample SOPs<br/>Markdown] --> C
    B --> C[ingest.py<br/>split on headings, ≤900 chars,<br/>100-char overlap]
    C --> D[Gemini embeddings<br/>768 dims, batches of 50,<br/>retry + resumable cache]
    D --> E[(index/embeddings.npy<br/>index/chunks.json)]
```

- 89 documents (79 Odoo pages, 10 SOPs) → 985 chunks → a 2.9 MB matrix, committed to git so the app works on first open.
- Each chunk keeps its title, section, source URL or file, and module tag (used for filtering and citations).

## 2. Online flow: answering a documentation question

```mermaid
flowchart TD
    Q[User question] --> E[Embed question<br/>Gemini]
    E --> S[Cosine similarity<br/>NumPy, optional module filter]
    S --> G{Best score ≥ 0.65?}
    G -- no --> R[Polite refusal<br/>no LLM call]
    G -- yes --> P[Prompt builder<br/>top 5 chunks as numbered DATA,<br/>rules: cite, steps, no outside knowledge]
    P --> L[Gemini LLM]
    L --> N{Answer or NO_ANSWER?}
    N -- answer --> A[Answer + cited sources]
    N -- NO_ANSWER --> X[Try live Odoo agent<br/>if configured, else related pages]
```

## 3. Online flow: the live Odoo agent

```mermaid
flowchart TD
    Q[Data question] --> M[1. LLM picks models<br/>from an allow-list]
    M -->|write request| W[Refuse: read-only]
    M --> F[2. Read real fields<br/>fields_get from Odoo]
    F --> PL[3. LLM writes a query plan<br/>model, domain, fields, order,<br/>group_by, sum]
    PL --> V[4. Validate<br/>models, fields, operators,<br/>values, limits, sensitive fields]
    V -- error --> PL
    V --> EX[5. Execute read-only<br/>search_read / search_count]
    EX -- Odoo error --> PL
    EX --> SU[6. LLM summarises the rows<br/>at most 50]
    SU --> OUT[Summary + table + the query shown]
```

The validation and execution steps loop back to planning at most 3 times (self-repair).

## Components

| File | Responsibility |
|---|---|
| `app.py` | Streamlit UI: chat, sources, feedback, Impact tab, Live Odoo tab |
| `odoomind/config.py` | Model names, chunk size, top_k, threshold, limits, time zone |
| `odoomind/llm.py` | Gemini `generate`, `generate_json`, `embed`; retries; friendly error types |
| `odoomind/ingest.py` | Load, chunk, embed, write the index (atomic, resumable) |
| `odoomind/retriever.py` | Load the index, cosine search, module filter |
| `odoomind/rag.py` | Prompt, refusal logic, citation parsing, sources |
| `odoomind/odoo_live.py` | Read-only Odoo client (JSON-2 or XML-RPC) |
| `odoomind/odoo_agent.py` | Agent loop: pick models, read schema, plan, validate, execute, repair, summarise |
| `odoomind/impact.py` | Savings calculator |
| `scripts/` | `fetch_odoo_docs.py`, `build_index.py`, `eval.py` |

## Security design

- **Secrets:** only in Streamlit Secrets or the local `.streamlit/secrets.toml` (git-ignored).
- **Prompt injection:** retrieved text and Odoo rows are labelled as data, and the model is told to ignore instructions inside them.
- **Read-only by construction:** the Odoo client rejects any method other than `search_read`, `search_count` and `fields_get`.
- **Least data:** allow-listed business models only (no HR, users or settings); password, token and bank fields blocked; at most 50 rows sent to the LLM.
- **Quota protection:** similarity gate, per-session question limit, daily-quota detection.
