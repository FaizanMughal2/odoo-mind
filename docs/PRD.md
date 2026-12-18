# OdooMind: Product Requirements Document

**Team:** [Team name] · **Event:** Pak Angels GenAI & Agentic AI, Cohort 12, Mid Hackathon · **Version:** 1.0, 18 Dec 2026

## 1. Problem statement

Staff at companies that run Odoo ERP lose time every day asking colleagues how to create a quotation, process a vendor bill or validate a transfer. Answers depend on whoever is free, are often inconsistent, and ignore the company's own rules (approval limits, return policy). New hires take weeks to become productive. Managers also wait for someone to pull simple figures from Odoo ("which invoices are overdue?").

General chatbots don't solve this. They mix up Odoo versions, invent menu paths, cite no sources, and know neither the company's procedures nor its live data.

## 2. Solution

**OdooMind** is an AI assistant for Odoo users:
- **Ask OdooMind (RAG):** plain-English answers from the official Odoo 20 documentation and the company's SOPs. Every answer has numbered citations and source links, and it says honestly when it doesn't know.
- **Live Odoo (AI agent):** questions about real data ("top 5 customers by sales", "overdue invoices"). The agent writes, validates, repairs and runs its own read-only queries.
- **Live answers for leaders:** a CEO or director asks "what deliveries are late?", "what stock is low?" or "who owes us money?" and gets the answer from live Odoo data in seconds, without opening reports or asking someone to prepare them.
- **Impact calculator:** shows the time and money saved, for leaders (live data) and staff (how-to answers).

## 3. Target users

| User | Need |
|---|---|
| Sales, purchase, warehouse and accounts staff | Step-by-step how-to answers while working |
| New hires | Self-service onboarding without interrupting colleagues |
| Team leads and managers | Quick answers from live data without building reports |
| Odoo partners and implementers | A support assistant to deploy at client sites |

## 4. Goals and non-goals

**Goals**
- Answer common Odoo questions in seconds, with sources.
- Apply company-specific policy (approval limits, returns, credit terms).
- Answer live-data questions safely (read-only).
- Refuse out-of-scope questions instead of guessing.

**Non-goals (this version)**
- Creating or changing records in Odoo.
- Covering every Odoo app. This version covers Sales, Purchase, Inventory, Accounting and CRM.
- User accounts or long-term storage of conversations.

## 5. User stories

1. As a salesperson, I ask "how do I create a quotation?" and get numbered steps with links to the official docs.
2. As a new hire, I ask "what discount can I give without approval?" and get the company's policy (5%) with the SOP cited.
3. As an accountant, I ask "how do I issue a credit note?" and can open the cited page to check.
4. As a manager, I ask "which customer invoices are overdue?" and get a table and a summary from live Odoo data.
5. As any user, I ask something off-topic and get a polite refusal, not an invented answer.
6. As a CEO or director, I ask what is late, what is in stock or who owes us money, and get the answer without opening Odoo reports.
7. As a decision maker, I enter my company size in the Impact tab and see the expected savings.

## 6. Functional requirements

| ID | Requirement | Status |
|---|---|---|
| F1 | Chat interface with conversation history | Done |
| F2 | Answers grounded only in retrieved documents, with [n] citations | Done |
| F3 | Expandable sources per answer (title, link, snippet) | Done |
| F4 | Refusal when retrieval similarity is below the threshold (no LLM call) or the model finds no answer; related pages shown | Done |
| F5 | Module filter (Sales, Purchase, Inventory, Accounting, CRM, Company Policy) | Done |
| F6 | Sample questions, clear chat, thumbs up/down feedback with counter | Done |
| F7 | Impact calculator with on-screen formula and assumptions | Done |
| F8 | Live Odoo AI agent: model selection, schema reading, query planning, validation, self-repair, summary | Done |
| F9 | Chat falls back to live data when the docs have no answer | Done |
| F10 | Per-session question limit (30) | Done |

## 7. Non-functional requirements

- **Cost:** runs entirely on free tiers (Streamlit Community Cloud, Gemini API free tier).
- **Performance:** documentation answers in a few seconds; live-agent answers in about 10–20 seconds.
- **Reliability:** retries with backoff; friendly messages for rate limits and daily quota; never shows a stack trace.
- **Security:** no secrets in the repository; context text treated as data, not instructions (prompt-injection defence); live access read-only with allow-listed models and blocked sensitive fields.
- **Works on first open:** the vector index is pre-built and committed.
- **Maintainability:** plain Python, with models and thresholds in one config file and the LLM provider behind one module.

## 8. Scope

**In scope:** 79 Odoo 20.0 documentation pages, 10 sample SOPs, RAG chat, live Odoo agent (read-only), Impact tab, evaluation script.

**Out of scope:** write actions in Odoo, other Odoo apps (HR, Manufacturing, POS…), authentication, analytics storage.

## 9. Tools and technologies

| Layer | Choice | Why |
|---|---|---|
| UI | Streamlit | Fast to build, free public hosting |
| LLM | Google Gemini `gemini-3.5-flash-lite` | Free tier, fast |
| Embeddings | Gemini `gemini-embedding-001` (768 dims) | Same API, no heavy local model |
| Vector search | NumPy cosine similarity | About 1,000 chunks; no vector database needed |
| Live data | Odoo JSON-2 API (Odoo 19+) or XML-RPC | Official, read-only methods only |
| Hosting | Streamlit Community Cloud + GitHub | Free and public |

## 10. Finance

### Cost of running
| Item | Hackathon demo | Notes at company scale |
|---|---|---|
| Hosting | Free (Streamlit Community Cloud) | Small cloud VM or the company's own server |
| LLM and embeddings | Free tier (Gemini API) | Paid tier billed per token, see below |
| Odoo | Existing company instance | API access needs a plan that includes it (Custom plan on Odoo Online, or Odoo.sh / self-hosted) |
| Development tools | Free (Python, GitHub) | — |

**API cost estimate at scale.** A documentation answer uses about 2,500 input tokens and 300 output tokens. As an illustration, Gemini's published paid price for Gemini 3.8 Flash is $0.75 per 1M input tokens and $3.75 per 1M output tokens (through 31 Dec 2026):
- Per question: 2,500 × $0.75/1M + 300 × $3.75/1M ≈ **$0.003**
- 2,167 staff questions/month (example below) ≈ **$6.50 per month**

A live-agent question uses about 3 LLM calls, so roughly 3–4× that. Check current pricing before budgeting, because prices change.

### Expected savings (same formula as the Impact tab)
The biggest saving is for leaders. Today a CEO or director who wants to know what is late, what stock is low or who owes money has to open Odoo, find the report, filter and export it, or wait for someone to prepare it. With OdooMind they just ask.

For each group:
- Questions per month = people × questions per person per week × 52 ÷ 12
- Hours saved = questions per month × minutes saved ÷ 60
- Money saved = hours saved × hourly cost

**Worked example (the Impact tab's defaults):**

| Group | People | Questions / week each | Minutes saved | Hourly cost | Questions / month | Hours / month | Saved / month |
|---|---|---|---|---|---|---|---|
| Leaders (live data) | 5 | 15 | 15 | PKR 5,000 | 325 | 81 | PKR 406,250 |
| Staff (how-to) | 50 | 10 | 6 | PKR 1,500 | 2,167 | 217 | PKR 325,000 |
| **Total** | | | | | | **298** | **PKR 731,250** |

That is **PKR 8.8 million per year**, and 56% of it comes from leaders getting live answers.

This is conservative: it ignores the time saved for the analyst or colleague who would have prepared the report or answered the question, faster decisions (spotting late deliveries or overdue invoices the same day), and faster onboarding.

## 11. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Hallucinated answers | Answers only from retrieved context; citations; similarity threshold; refusal path; eval set |
| Prompt injection via documents or data | Context and rows passed as data with explicit instructions to ignore commands; live access read-only |
| Free-tier quota exhausted | Similarity gate skips LLM calls for off-topic questions; per-session limit; resumable index build; friendly quota message; provider isolated in `llm.py` |
| Agent writes a bad query | Validation against the live schema; self-repair loop (3 attempts); bounded rows |
| Data exposure in live mode | Allow-listed models only; sensitive fields blocked; read-only user recommended; at most 50 rows sent to the LLM |
| Odoo version differences | Live schema read at runtime; JSON-2 and XML-RPC both supported |
| Outdated documentation | `scripts/fetch_odoo_docs.py` and `build_index.py` rebuild the knowledge base from the source repo |

## 12. Success metrics

| Metric | Target | Current |
|---|---|---|
| In-scope eval questions answered correctly with sources | ≥ 80% | 25/25 (100%) after fixes |
| Out-of-scope questions refused | 100% | 5/5 |
| Answers with sources shown | 100% | 100% |
| Thumbs-up rate in pilot | ≥ 75% | To be measured |
| Time to answer (docs) | < 10 s | A few seconds |

## 13. Future roadmap

1. **Action agent:** with user confirmation, create quotations, register payments and validate transfers in Odoo.
2. **Embedded in Odoo:** an Odoo module that adds OdooMind as a chat panel inside the Odoo UI, using the user's own access rights.
3. **More apps:** Manufacturing, HR, POS, Project.
4. **Company onboarding:** companies upload their own SOPs, and the index updates automatically.
5. **Feedback loop:** store thumbs up/down to find gaps and improve documents and prompts.
6. **Multilingual:** Urdu and Roman Urdu questions and answers.
