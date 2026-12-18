# OdooMind: Demo Video Script (about 5 minutes)

**Before recording:**
- Open the live app a few minutes early to wake it up.
- Clear the chat.
- If you show the Live Odoo tab, start the Odoo server and check one question works.
- Close other tabs and notifications.

| Time | Section | On screen | What to say |
|---|---|---|---|
| 0:00–0:30 | Name and problem | Title slide, then problem slide | "Hi, we are [team]. This is OdooMind. In companies running Odoo, staff constantly ask colleagues things like *how do I create a vendor bill?* New hires take weeks to learn the system, and ChatGPT often gives wrong menus for the wrong Odoo version, with no sources and no idea of the company's own rules." |
| 0:30–1:00 | Solution | Solution slide | "OdooMind answers in plain English from the official Odoo 20 documentation and the company's own SOPs. Every answer shows its sources, and it says so when it doesn't know. An AI agent can also read live Odoo data, safely and read-only." |
| 1:00–1:30 | Tech stack | Tech stack slide | "It's built with Streamlit and Google Gemini: Gemini Flash-Lite for answers and Gemini embeddings for search, with NumPy as the vector search, deployed free on Streamlit Community Cloud." |
| 1:30–2:00 | Architecture | High-level diagram | "Offline, we split 79 Odoo pages and 10 SOPs into about a thousand chunks and embed them. When you ask a question, we embed it, find the five closest chunks, and Gemini writes an answer only from those chunks, with citations. If nothing is close enough, we refuse without calling the model at all. For live data, an agent picks the Odoo models, reads their real fields, writes its own query, validates it and fixes it if Odoo returns an error." |
| 2:00–2:40 | Demo 1: how-to | App, chat tab | Click the sample **"How do I create a quotation in Odoo Sales?"**. Open **Sources**. "Numbered steps, each one cited, and the links go to the official docs." Then type **"refund a customer"**. "Short, casual questions work too." |
| 2:40–3:10 | Demo 2: company policy | Chat | Type **"What discount can a salesperson give without approval?"**. "This comes from the company's own SOP: 5%. A general chatbot can't know this." |
| 3:10–3:30 | Demo 3: out of scope | Chat | Type **"What is the weather today in Lahore?"**. "It refuses politely instead of inventing an answer." |
| 3:30–4:10 | Demo 4: live agent | Live Odoo tab | Click **"Top 5 customers by total sales"**. Open **"How the agent got this"**. "The AI wrote this query itself, grouping confirmed orders by customer and summing the totals. It's validated and read-only." Then type **"Delete all invoices"**. "It refuses: read-only by design." |
| 4:10–4:35 | Demo 5: impact | Impact tab | Change employees to 100. "The biggest saving is for leaders: a director no longer opens reports to see what's late or what's in stock, they just ask. Five leaders save 81 hours and PKR 406,000 a month, and 50 staff asking how-to questions save another 217 hours. In total that's PKR 731,000 a month, or 8.8 million a year. The formula and assumptions are on screen." |
| 4:35–5:00 | Team and close | Team slide, then thank-you slide | "[Name] built the RAG pipeline, [Name] the agent, [Name] the UI and data, [Name] the docs and presentation. Next, the agent will *act* in Odoo, with confirmation. Thank you!" |

**If the live Odoo tab isn't available in the deployed app**, show it from a local run, or replace Demo 4 with the architecture slide and say: "In a company deployment, the same agent connects read-only to their Odoo."
