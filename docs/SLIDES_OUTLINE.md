# OdooMind: Slides Outline (about 11 slides)

**1. Title**
- OdooMind: ask Odoo anything
- AI assistant for Odoo ERP users: answers from docs and SOPs, plus an agent over live data
- Team name · Pak Angels GenAI & Agentic AI, Cohort 12

**2. Problem**
- Staff interrupt colleagues for "how do I…?" in Odoo, many times a day
- New hires take weeks to become productive
- ChatGPT guesses: wrong Odoo version, made-up menus, no sources, doesn't know *your* policies or data

**3. Solution**
- Plain-English answers from the official Odoo 20 docs and the company's SOPs
- Every answer cites its sources, and it says "I don't know" when it doesn't
- An AI agent reads live Odoo data, read-only

**4. Demo: documentation answers** *(screenshot: quotation steps with Sources open)*

**5. Demo: company policy and refusal** *(screenshot: "discount without approval?" → 5% from SOP; weather → polite refusal)*

**6. Demo: live Odoo agent** *(screenshot: "Top 5 customers by total sales" with table and the query the AI wrote)*

**7. How it works: RAG explained simply**
- 1) Split documents into small pieces and turn each into numbers (embeddings)
- 2) Find the pieces closest to the question
- 3) The LLM writes the answer *only* from those pieces and cites them
- No match means no guess

**8. Architecture** *(redraw the high-level diagram from docs/ARCHITECTURE.md)*
- User → Streamlit → Docs search | Odoo agent → Gemini → Answer with sources

**9. Tech stack**
- Streamlit · Gemini 3.5 Flash-Lite · Gemini embeddings · NumPy vector search · Odoo JSON-2 API · Streamlit Cloud + GitHub
- 100% free tier

**10. Impact**
- Leaders (live data): 5 managers × 15 questions/week × 15 min saved (no report to open) at PKR 5,000/hour → **81 hours, PKR 406,250/month**
- Staff (how-to): 50 employees × 10 questions/week × 6 min saved at PKR 1,500/hour → **217 hours, PKR 325,000/month**
- Total → **298 hours/month, PKR 731K/month, PKR 8.8M/year**
- Eval: 25/25 in-scope answered with correct sources, 5/5 off-topic refused

**11. Team** *(placeholders)*
- [Name], [role]: [contribution]
- [Name], [role]: [contribution]
- [Name], [role]: [contribution]

**12. Future work**
- Action agent: create quotations, register payments, validate transfers (with confirmation)
- An Odoo module that embeds OdooMind inside Odoo with the user's own access rights
- More apps (Manufacturing, HR, POS), Urdu support, companies upload their own SOPs

**13. Thank you**
- Live app: [Streamlit URL] · Code: [GitHub URL]
- Questions?
