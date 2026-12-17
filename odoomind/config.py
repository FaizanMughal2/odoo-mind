"""All tunable settings in one place.

Model names were checked against the Gemini API docs on 2026-12-17
(https://ai.google.dev/gemini-api/docs/models and /embeddings). They change often:
if a model is retired, change it here only.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# --- Models -----------------------------------------------------------------
# Fast, free-tier text model. Alternative: "gemini-4-hydrogen" (also free tier).
GENERATION_MODEL = "gemini-3.5-flash-lite"
# Current Gemini embedding model. It takes no task_type; the task goes in the text
# instead (see llm.embed). "gemini-embedding-001" is also supported by llm.py.
EMBEDDING_MODEL = "gemini-embedding-001"
# 768 keeps the committed index small; gemini-embedding-2 supports 128..3072.
EMBEDDING_DIM = 768
MAX_OUTPUT_TOKENS = 1024

# --- Data and index ---------------------------------------------------------
DATA_DIRS = [ROOT / "data" / "odoo_docs", ROOT / "data" / "sops"]
INDEX_DIR = ROOT / "index"
EMBEDDINGS_FILE = INDEX_DIR / "embeddings.npy"
CHUNKS_FILE = INDEX_DIR / "chunks.json"

MODULES = {
    "sales": "Sales",
    "purchase": "Purchase",
    "inventory": "Inventory",
    "accounting": "Accounting",
    "crm": "CRM",
    "company_policy": "Company Policy",
}

# --- Chunking ---------------------------------------------------------------
CHUNK_MAX_CHARS = 900      # paragraphs are packed up to this size; sections always start a new chunk
CHUNK_OVERLAP_CHARS = 100  # tail of the previous chunk repeated at the start of the next
EMBED_BATCH_SIZE = 50      # texts per embed request during index build

# --- Retrieval and answering ------------------------------------------------
TOP_K = 5
# If the best cosine similarity is below this, we refuse without calling the LLM.
# Tuned with scripts/eval.py --retrieval-only (see README).
MIN_SIMILARITY = 0.65  # eval 2026-12-18: in-scope min 0.701, out-of-scope max 0.592

# --- Live Odoo --------------------------------------------------------------
# Odoo stores datetimes in UTC. "Today" for users is computed in this offset (Pakistan = UTC+5).
LOCAL_UTC_OFFSET_HOURS = 5

# --- App limits -------------------------------------------------------------
MAX_QUESTIONS_PER_SESSION = 30
MAX_QUESTION_CHARS = 500
HISTORY_TURNS = 2  # previous Q/A pairs given to the model for follow-up questions

# --- Retries ----------------------------------------------------------------
RETRIES_APP = 2      # keep the UI responsive
RETRIES_BUILD = 6    # index build can wait longer on rate limits
