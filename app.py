"""OdooMind: ask Odoo ERP questions in plain English, answered from documentation with sources."""

from __future__ import annotations

import logging
import uuid

import pandas as pd
import streamlit as st

from odoomind import config, impact, llm, odoo_live, rag
from odoomind.retriever import Retriever

log = logging.getLogger("odoomind")

st.set_page_config(page_title="OdooMind", page_icon="🧠", layout="wide")

SAMPLE_QUESTIONS = [
    "How do I create a quotation in Odoo Sales?",
    "How do I convert a lead into an opportunity?",
    "How do I create a vendor bill from a purchase order?",
    "How do I configure receipts in two steps?",
    "How do I issue a credit note for a customer invoice?",
    "What discount can a salesperson give without approval?",
]

MODULE_CHOICES = {"All modules": None, **{label: key for key, label in config.MODULES.items()}}


# --- State ------------------------------------------------------------------

def init_state() -> None:
    ss = st.session_state
    ss.setdefault("messages", [])        # {"id", "role", "content", "sources", "refused"}
    ss.setdefault("questions_asked", 0)
    ss.setdefault("pending_question", None)


@st.cache_resource(show_spinner="Loading the knowledge base…")
def load_retriever() -> Retriever:
    return Retriever()


def feedback_counts() -> tuple[int, int]:
    ups = downs = 0
    for msg in st.session_state.messages:
        value = st.session_state.get(f"fb_{msg['id']}")
        if value == 1:
            ups += 1
        elif value == 0:
            downs += 1
    return ups, downs


# --- Sidebar ----------------------------------------------------------------

def sidebar() -> str | None:
    with st.sidebar:
        st.markdown("### 🧠 OdooMind")
        st.caption(
            "An AI assistant for Odoo ERP users. Ask how to do something in Sales, Purchase, "
            "Inventory, Accounting or CRM, or ask about company procedures. Every answer is "
            "grounded in documents and shows its sources."
        )
        module_label = st.selectbox("Search in", list(MODULE_CHOICES), index=0)

        st.markdown("**Try a sample question**")
        for q in SAMPLE_QUESTIONS:
            if st.button(q, key=f"sample_{q}", width="stretch"):
                st.session_state.pending_question = q

        st.divider()
        ups, downs = feedback_counts()
        c1, c2 = st.columns(2)
        c1.metric("👍 Helpful", ups)
        c2.metric("👎 Not helpful", downs)
        left = config.MAX_QUESTIONS_PER_SESSION - st.session_state.questions_asked
        st.caption(f"Questions left in this session: **{max(left, 0)}** of {config.MAX_QUESTIONS_PER_SESSION}")
        if st.button("🗑️ Clear chat", width="stretch"):
            for msg in st.session_state.messages:
                st.session_state.pop(f"fb_{msg['id']}", None)
            st.session_state.messages = []
            st.rerun()

        st.divider()
        st.caption(
            "**Knowledge base:** a curated set of public [Odoo 20.0 documentation]"
            "(https://www.odoo.com/documentation/20.0/) pages (CC BY-SA 4.0, © Odoo S.A.) plus "
            "**fictional** sample SOPs for an imaginary company, *Acme Trading Pvt Ltd*. "
            "No real company data is used. Answers can still be wrong: check the sources."
        )
    return MODULE_CHOICES[module_label]


# --- Chat -------------------------------------------------------------------

def render_sources(sources: list[dict], related: bool = False) -> None:
    if not sources:
        return
    label = f"🔎 Related pages ({len(sources)})" if related else f"📚 Sources ({len(sources)})"
    with st.expander(label, expanded=related):
        for s in sources:
            where = s["section"] or s["title"]
            if s["source"].startswith("http"):
                st.markdown(f"**[{s['number']}] [{where}]({s['source']})** · `{config.MODULES[s['module']]}`")
            else:
                st.markdown(f"**[{s['number']}] {where}** · `Company Policy (sample)` · `{s['source']}`")
            st.caption(s["snippet"])


def render_message(msg: dict) -> None:
    with st.chat_message(msg["role"], avatar="🧑‍💼" if msg["role"] == "user" else "🧠"):
        st.markdown(msg["content"])
        if msg["role"] == "assistant":
            if msg.get("live"):
                render_live(msg["live"])
            else:
                render_sources(msg.get("sources", []), related=msg.get("refused", False))
            if not msg.get("error"):
                st.feedback("thumbs", key=f"fb_{msg['id']}")


def history_pairs() -> list[tuple[str, str]]:
    """(question, answer) pairs of earlier, successful turns, for follow-up questions."""
    pairs, msgs = [], st.session_state.messages
    for i in range(len(msgs) - 1):
        if msgs[i]["role"] == "user" and msgs[i + 1]["role"] == "assistant" and not msgs[i + 1].get("refused"):
            pairs.append((msgs[i]["content"], msgs[i + 1]["content"]))
    return pairs


def ask(question: str, module: str | None, retriever: Retriever) -> dict:
    """Run the RAG pipeline and turn any failure into a friendly message (never a stack trace)."""
    msg = {"id": uuid.uuid4().hex[:10], "role": "assistant", "sources": [], "refused": False}
    try:
        ans = rag.answer(question, retriever, module=module, history=history_pairs())
        if ans.refused and odoo_live.load_settings() is not None:
            live = live_lookup(question)  # maybe it is a question about live data
            if live:
                msg.update(content=live["summary"], live=live)
                return msg
        msg["content"] = ans.text
        msg["refused"] = ans.refused
        msg["sources"] = [s.__dict__ for s in ans.sources]
        if ans.refused and module:
            msg["content"] += f"\n\n*You are searching only in **{config.MODULES[module]}**. Try **All modules**.*"
    except llm.LLMError as exc:
        log.warning("LLM error: %s", exc)
        msg.update(content=f"⚠️ {exc.user_message}", error=True)
    except Exception:  # noqa: BLE001 - last line of defence for the public demo
        log.exception("Unexpected error while answering")
        msg.update(content="⚠️ Something went wrong on our side. Please try again.", error=True)
    return msg


def chat_tab(module: str | None, retriever: Retriever) -> None:
    if not st.session_state.messages:
        st.info(
            "👋 Ask a question such as *\"How do I validate a delivery?\"* or pick a sample "
            "question in the sidebar. OdooMind answers only from its documents and tells you "
            "when it does not know."
        )
    for msg in st.session_state.messages:
        render_message(msg)

    limit_reached = st.session_state.questions_asked >= config.MAX_QUESTIONS_PER_SESSION
    typed = st.chat_input(
        "Session question limit reached. Thanks for trying OdooMind!" if limit_reached
        else "Ask about Odoo Sales, Purchase, Inventory, Accounting, CRM or company SOPs…",
        disabled=limit_reached,
        max_chars=config.MAX_QUESTION_CHARS,
    )
    question = typed or st.session_state.pending_question
    st.session_state.pending_question = None
    if not question or limit_reached:
        return
    question = question.strip()[: config.MAX_QUESTION_CHARS]

    user_msg = {"id": uuid.uuid4().hex[:10], "role": "user", "content": question}
    render_message(user_msg)
    with st.spinner("Searching the documentation…"):
        answer_msg = ask(question, module, retriever)
    st.session_state.messages += [user_msg, answer_msg]
    if not answer_msg.get("error"):
        st.session_state.questions_asked += 1
    st.rerun()  # redraw so the sidebar counters and feedback buttons are current


# --- Impact -----------------------------------------------------------------

def impact_tab() -> None:
    st.subheader("💰 What could OdooMind save your company?")
    st.caption("Change the inputs to match your company. All numbers update instantly.")

    c1, c2, c3, c4 = st.columns(4)
    employees = c1.number_input("Employees using Odoo", 1, 100_000, 50, step=5)
    per_week = c2.number_input("Odoo questions per employee per week", 0.0, 100.0, 10.0, step=1.0)
    minutes = c3.number_input("Minutes saved per question", 0.0, 120.0, 6.0, step=1.0,
                              help="Time no longer spent asking a colleague, searching or waiting for an answer.")
    currency = c4.selectbox("Currency", ["PKR", "USD", "EUR", "GBP"], index=0)
    hourly = st.number_input(f"Average fully loaded cost of one employee hour ({currency})", 0.0,
                             1_000_000.0, 1500.0 if currency == "PKR" else 25.0, step=100.0 if currency == "PKR" else 1.0)

    r = impact.calculate(employees, per_week, minutes, hourly)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Questions answered / month", f"{r.questions_per_month:,.0f}")
    m2.metric("Hours saved / month", f"{r.hours_saved_per_month:,.0f}")
    m3.metric(f"Saved / month ({currency})", f"{r.money_saved_per_month:,.0f}")
    m4.metric(f"Saved / year ({currency})", f"{r.money_saved_per_year:,.0f}")

    rows = impact.monthly_series(employees, per_week, minutes, hourly, adoption_months=6)
    df = pd.DataFrame(rows)
    df["Month"] = df["month"].map(lambda m: f"M{m:02d}")
    st.markdown(f"**Cumulative savings in the first year ({currency})**, with usage ramping up to 100% over 6 months")
    st.bar_chart(df.set_index("Month")["cumulative"], y_label=currency, color="#714B67")

    with st.expander("📐 Formula and assumptions", expanded=True):
        st.markdown(
            f"""
- **Questions per month** = employees × questions per employee per week × 52 ÷ 12
  = {employees:,} × {per_week:g} × 4.33 = **{r.questions_per_month:,.0f}**
- **Hours saved per month** = questions per month × minutes saved ÷ 60 = **{r.hours_saved_per_month:,.0f} h**
- **Money saved per month** = hours saved × hourly cost = **{currency} {r.money_saved_per_month:,.0f}**

Assumptions:
- Each answered question saves the asker's time. Time saved for the colleague who would
  otherwise have been interrupted is **not** counted, so this is conservative.
- The chart assumes adoption grows linearly to 100% over the first 6 months. The headline
  metrics show full adoption.
- Running cost of this demo is zero (free tiers). At company scale, API cost is small
  compared with the savings: see the PRD's finance section.
- Faster onboarding of new hires is a further benefit that is not included in the numbers.
"""
        )


# --- Live Odoo (demo) ---------------------------------------------------------

@st.cache_resource(ttl=3600, show_spinner="Connecting to Odoo…")
def get_odoo_client() -> odoo_live.OdooClient:
    settings = odoo_live.load_settings()
    if settings is None:
        raise odoo_live.OdooError("not configured", "Live Odoo is not configured.")
    return odoo_live.OdooClient(settings)


def live_lookup(question: str) -> dict | None:
    """Answer from live Odoo data if the question matches a read-only query, else None."""
    try:
        key, params = odoo_live.route(question)
        if key is None:
            return None
        result = odoo_live.run_query(get_odoo_client(), key, params)
        try:
            summary = odoo_live.summarise(question, result)
        except llm.LLMError as exc:
            summary = f"*(AI summary unavailable: {exc.user_message})*"
    except odoo_live.OdooError as exc:
        log.warning("Odoo error: %s", exc)
        get_odoo_client.clear()
        return None
    return {"summary": f"🔌 **From your live Odoo data:** {result.query.label}, {result.total} record(s)\n\n{summary}",
            "rows": result.rows, "columns": result.query.columns, "model": result.query.model,
            "domain": repr(result.domain), "limit": result.params["limit"]}


def render_live(live: dict) -> None:
    if live["rows"]:
        st.dataframe(pd.DataFrame(live["rows"]).rename(columns=live["columns"]), hide_index=True, width="stretch")
    with st.expander("🔍 How this was fetched (read-only)"):
        st.markdown(f"Model `{live['model']}`, method `search_read`, at most {live['limit']} rows.")
        st.code(f"domain = {live['domain']}", language="python")


def run_live(question: str, key: str | None = None, params: dict | None = None) -> None:
    """Route (if needed), run one read-only query, summarise, and store the result for display."""
    ss = st.session_state
    try:
        if key is None:
            key, params = odoo_live.route(question)
        if key is None:
            ss.live = {"error": "I can only answer these read-only questions about your Odoo data: "
                       + ", ".join(q.label.lower() for q in odoo_live.QUERIES.values())
                       + ". I never create, change or delete anything."}
            return
        client = get_odoo_client()
        result = odoo_live.run_query(client, key, params)
        try:
            result.summary = odoo_live.summarise(question, result)
        except llm.LLMError as exc:
            result.summary = f"*(AI summary unavailable: {exc.user_message})*"
        ss.live = {"question": question, "result": result}
        ss.questions_asked += 1
    except odoo_live.OdooError as exc:
        log.warning("Odoo error: %s", exc)
        get_odoo_client.clear()
        ss.live = {"error": f"⚠️ {exc.user_message}"}
    except Exception:  # noqa: BLE001
        log.exception("Live Odoo failure")
        ss.live = {"error": "⚠️ Something went wrong while reading Odoo. Please try again."}


def live_tab() -> None:
    st.subheader("🔌 Ask your live Odoo data")
    st.caption(
        "Connected **read-only** to a demo Odoo database. OdooMind can only *read* a fixed set of "
        "records. It never creates, edits or deletes anything, and the AI only sees the rows shown below."
    )
    if st.session_state.questions_asked >= config.MAX_QUESTIONS_PER_SESSION:
        st.info("Session question limit reached. Thanks for trying OdooMind!")
        return

    st.markdown("**Quick questions**")
    cols = st.columns(3)
    for i, q in enumerate(odoo_live.QUERIES.values()):
        if cols[i % 3].button(q.label, key=f"live_{q.key}", width="stretch"):
            run_live(f"Show {q.label.lower()}", q.key, {})

    with st.form("live_form", clear_on_submit=False, border=False):
        question = st.text_input("Or ask in your own words",
                                 placeholder="e.g. Which invoices of Deco Addict are overdue?",
                                 max_chars=config.MAX_QUESTION_CHARS)
        if st.form_submit_button("Ask Odoo") and question.strip():
            run_live(question.strip())

    live = st.session_state.get("live")
    if not live:
        return
    if "error" in live:
        st.warning(live["error"])
        return
    r: odoo_live.LiveResult = live["result"]
    st.markdown(f"##### {r.query.label}: {r.total} record(s)")
    st.markdown(r.summary)
    if r.rows:
        df = pd.DataFrame(r.rows).rename(columns=r.query.columns)
        st.dataframe(df, hide_index=True, width="stretch")
    with st.expander("🔍 How this was fetched (read-only)"):
        st.markdown(f"Model `{r.query.model}`, method `search_read`, at most {r.params['limit']} rows.")
        st.code(f"domain = {r.domain!r}", language="python")


# --- Main -------------------------------------------------------------------

def main() -> None:
    init_state()
    module = sidebar()
    st.title("🧠 OdooMind")
    st.markdown("**Ask Odoo anything.** Plain-English answers from the documentation and your SOPs, with sources.")

    try:
        retriever = load_retriever()
    except Exception:  # noqa: BLE001
        log.exception("Could not load index")
        st.error("The knowledge base could not be loaded. The owner needs to rebuild the index "
                 "(`python scripts/build_index.py`).")
        st.stop()

    live_enabled = odoo_live.load_settings() is not None  # feature flag: tab hidden without credentials
    names = ["💬 Ask OdooMind", "📈 Impact"] + (["🔌 Live Odoo (demo)"] if live_enabled else [])
    tabs = st.tabs(names, key="main_tabs")
    with tabs[1]:
        impact_tab()
    if live_enabled:
        with tabs[2]:
            live_tab()
    with tabs[0]:
        chat_tab(module, retriever)


main()
