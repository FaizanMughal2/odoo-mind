"""OdooMind: ask Odoo ERP questions in plain English, answered from documentation with sources."""

from __future__ import annotations

import logging
import uuid
from collections import OrderedDict

import pandas as pd
import streamlit as st

from odoomind import config, impact, llm, odoo_agent, odoo_live, rag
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

MAX_STORED_SESSIONS = 500  # oldest conversations are dropped first


@st.cache_resource
def chat_store() -> OrderedDict:
    """Server-side memory of conversations, keyed by the session id in the URL (?sid=...).

    Streamlit's session_state is reset when the page is refreshed. Keeping a copy here lets a
    refresh restore the conversation. It lives in memory only: an app restart clears it.
    """
    return OrderedDict()


def _session_id() -> str:
    sid = st.query_params.get("sid", "")
    if not (len(sid) == 32 and all(c in "0123456789abcdef" for c in sid)):
        sid = uuid.uuid4().hex
        st.query_params["sid"] = sid
    return sid


def init_state() -> None:
    ss = st.session_state
    if "sid" not in ss:  # first run of this browser session (new visit or a page refresh)
        ss.sid = _session_id()
        saved = chat_store().get(ss.sid)
        if saved:
            ss.messages = saved["messages"]
            ss.questions_asked = saved["questions_asked"]
            if saved.get("live"):
                ss.live = saved["live"]
            for key, value in saved["feedback"].items():
                ss[key] = value
    ss.setdefault("messages", [])        # {"id", "role", "content", "sources", "refused"}
    ss.setdefault("questions_asked", 0)
    ss.setdefault("pending_question", None)


def save_state() -> None:
    """Copy this session's conversation to the server-side store (survives a page refresh)."""
    ss = st.session_state
    store = chat_store()
    store[ss.sid] = {
        "messages": list(ss.messages),
        "questions_asked": ss.questions_asked,
        "live": ss.get("live"),
        "feedback": {f"fb_{m['id']}": ss[f"fb_{m['id']}"] for m in ss.messages
                     if ss.get(f"fb_{m['id']}") is not None},
    }
    store.move_to_end(ss.sid)
    while len(store) > MAX_STORED_SESSIONS:
        store.popitem(last=False)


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
            save_state()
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
            if live and "summary" in live:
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
    save_state()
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

LIVE_EXAMPLES = [
    "How many sales orders were created today?",
    "Top 5 customers by total sales",
    "Which customer invoices are overdue?",
    "Which products have less than 10 units on hand?",
    "Show late deliveries",
    "Unpaid vendor bills grouped by vendor",
]


@st.cache_resource(ttl=3600, show_spinner="Connecting to Odoo…")
def get_odoo_client() -> odoo_live.OdooClient:
    settings = odoo_live.load_settings()
    if settings is None:
        raise odoo_live.OdooError("not configured", "Live Odoo is not configured.")
    return odoo_live.OdooClient(settings)


def agent_answer(question: str) -> dict:
    """Run the Odoo agent. Always returns a dict: {"summary", ...} on success or {"error"}."""
    try:
        r = odoo_agent.answer(get_odoo_client(), question)
    except odoo_agent.AgentError as exc:
        return {"error": exc.user_message, "not_data": True}
    except odoo_live.OdooError as exc:
        log.warning("Odoo error: %s", exc)
        get_odoo_client.clear()
        return {"error": f"⚠️ {exc.user_message}"}
    except llm.LLMError as exc:
        return {"error": f"⚠️ {exc.user_message}"}
    except Exception:  # noqa: BLE001
        log.exception("Odoo agent failure")
        return {"error": "⚠️ Something went wrong while reading Odoo. Please try again."}
    return {
        "summary": f"🔌 **From your live Odoo data** "
                   + (f"({len(r.rows)} group(s) from {r.total} record(s))" if r.plan["group_by"] or r.plan["sum"]
                      else f"({r.total} matching record(s))") + f"\n\n{r.summary}",
        "rows": r.rows, "columns": r.columns, "model": r.model, "plan": r.plan, "steps": r.steps,
    }


def live_lookup(question: str) -> dict | None:
    """Used by the chat tab when the docs have no answer: live data result, or None."""
    res = agent_answer(question)
    return None if "error" in res and res.get("not_data") else res


def render_live(live: dict) -> None:
    if "error" in live:
        st.warning(live["error"])
        return
    if live["rows"]:
        st.dataframe(pd.DataFrame(live["rows"]).rename(columns=live["columns"]), hide_index=True, width="stretch")
    with st.expander("🤖 How the agent got this (read-only)"):
        for step in live["steps"]:
            st.markdown(f"- {step}")
        p = live["plan"]
        st.markdown(f"**Query the AI wrote** ({p['explain']}):")
        st.code(f"model    = {p['model']!r}\ndomain   = {p['domain']!r}\nfields   = {p['fields']!r}\n"
                f"order    = {p['order']!r}\nlimit    = {p['limit']}\ngroup_by = {p['group_by']!r}\n"
                f"sum      = {p['sum']!r}", language="python")


def live_tab() -> None:
    st.subheader("🔌 Ask your live Odoo data")
    st.caption(
        "An AI agent reads your Odoo database to answer. It picks the right models, reads their fields, "
        "writes its own query and fixes it if Odoo returns an error. Access is **read-only**: it can never "
        "create, edit or delete records, and HR, users and settings are off-limits."
    )
    if st.session_state.questions_asked >= config.MAX_QUESTIONS_PER_SESSION:
        st.info("Session question limit reached. Thanks for trying OdooMind!")
        return

    question = None
    st.markdown("**Try an example**")
    cols = st.columns(3)
    for i, q in enumerate(LIVE_EXAMPLES):
        if cols[i % 3].button(q, key=f"live_ex_{i}", width="stretch"):
            question = q
    with st.form("live_form", border=False):
        typed = st.text_input("Or ask anything about your data",
                              placeholder="e.g. Total invoiced amount per customer this year",
                              max_chars=config.MAX_QUESTION_CHARS)
        if st.form_submit_button("Ask Odoo") and typed.strip():
            question = typed.strip()

    if question:
        with st.spinner("The agent is querying Odoo…"):
            st.session_state.live = {"question": question, **agent_answer(question)}
        st.session_state.questions_asked += 1

    live = st.session_state.get("live")
    if live:
        st.markdown(f"**Q:** {live['question']}")
        if "summary" in live:
            st.markdown(live["summary"])
        render_live(live)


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
    save_state()  # also captures feedback clicks and Live Odoo answers


main()
