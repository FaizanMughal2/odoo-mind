"""Load the knowledge base, split it into chunks, embed them and save the index."""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np

from . import config, llm


@dataclass
class Document:
    title: str
    source: str  # public URL for Odoo docs, repo path for SOPs
    module: str
    path: str
    body: str


@dataclass
class Chunk:
    id: str
    title: str
    section: str
    source: str
    module: str
    text: str


def parse_document(path: Path) -> Document:
    """Files start with a small header block between '---' lines (title, source_url, module)."""
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
    if not m:
        raise ValueError(f"{path}: missing '---' header block")
    meta = {}
    for line in m.group(1).splitlines():
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip()
    for required in ("title", "source_url", "module"):
        if not meta.get(required):
            raise ValueError(f"{path}: header is missing '{required}'")
    if meta["module"] not in config.MODULES:
        raise ValueError(f"{path}: unknown module '{meta['module']}'")
    rel = path.relative_to(config.ROOT).as_posix()
    return Document(meta["title"], meta["source_url"], meta["module"], rel, m.group(2).strip())


def load_documents() -> list[Document]:
    docs = []
    for folder in config.DATA_DIRS:
        for path in sorted(folder.glob("*.md")):
            docs.append(parse_document(path))
    return docs


# --- Chunking ---------------------------------------------------------------

_SENTENCE_RE = re.compile(r"(?<=[.!?:])\s+(?=[A-Z0-9*\-\[(])")


def _split_long(paragraph: str, limit: int) -> list[str]:
    """Split an over-long paragraph on sentence boundaries (words as a last resort)."""
    sentences: list[str] = []
    for sentence in _SENTENCE_RE.split(paragraph):
        while len(sentence) > limit:  # one giant "sentence" (e.g. a table): cut on a space
            cut = sentence.rfind(" ", 0, limit)
            cut = cut if cut > limit // 2 else limit
            sentences.append(sentence[:cut].strip())
            sentence = sentence[cut:].strip()
        if sentence:
            sentences.append(sentence)

    pieces, current = [], ""
    for sentence in sentences:
        if current and len(current) + 1 + len(sentence) > limit:
            pieces.append(current)
            current = sentence
        else:
            current = f"{current} {sentence}".strip()
    if current:
        pieces.append(current)
    return pieces


def _overlap_tail(text: str, size: int) -> str:
    """Last ~size characters of text, starting at a sentence or word boundary."""
    if len(text) <= size:
        return text
    tail = text[-size:]
    m = _SENTENCE_RE.search(tail)
    if m and m.end() < len(tail) - 20:
        return tail[m.end():]
    space = tail.find(" ")
    return tail[space + 1:] if space != -1 else tail


def _sections(body: str) -> list[tuple[str, str]]:
    """Split markdown into (heading path, text) pairs on #/##/### headings."""
    sections: list[tuple[str, str]] = []
    path: list[str] = []
    buf: list[str] = []

    def flush():
        text = "\n".join(buf).strip()
        if text:
            sections.append((" > ".join(path), text))
        buf.clear()

    for line in body.splitlines():
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            flush()
            level = len(m.group(1))
            path[:] = path[: level - 1] + [m.group(2).strip()]
        else:
            buf.append(line)
    flush()
    return sections


def _merge_small_sections(sections: list[tuple[str, str]], limit: int) -> list[tuple[str, str]]:
    """Join consecutive short sections (keeping their headings inline) while they fit in one chunk.

    Many doc pages have short sections; one chunk per section would waste embedding quota
    and give the model fragments without context.
    """
    merged: list[tuple[str, str]] = []
    for path, text in sections:
        if merged and len(merged[-1][1]) + len(text) + 60 <= limit:
            prev_path, prev_text = merged[-1]
            heading = path.split(" > ")[-1]
            merged[-1] = (prev_path, f"{prev_text}\n\n**{heading}**\n\n{text}")
        else:
            merged.append((path, text))
    return merged


def chunk_document(doc: Document) -> list[Chunk]:
    limit, overlap = config.CHUNK_MAX_CHARS, config.CHUNK_OVERLAP_CHARS
    chunks: list[Chunk] = []
    for section, text in _merge_small_sections(_sections(doc.body), limit):
        # 1. Paragraphs, with over-long ones split on sentence boundaries.
        paragraphs: list[str] = []
        for p in re.split(r"\n\s*\n", text):
            p = p.strip()
            if p:
                paragraphs.extend(_split_long(p, limit - overlap) if len(p) > limit - overlap else [p])
        # 2. Pack paragraphs into pieces of up to `limit` chars; each new piece starts with an overlap tail.
        pieces: list[str] = []
        current = ""
        for p in paragraphs:
            if current and len(current) + 2 + len(p) > limit:
                pieces.append(current)
                tail = _overlap_tail(current, overlap)
                current = f"{tail}\n\n{p}" if len(tail) + 2 + len(p) <= limit else p
            else:
                current = f"{current}\n\n{p}" if current else p
        if current:
            pieces.append(current)
        # 3. Never split a section into a tiny orphan: merge a short last piece back.
        if len(pieces) > 1 and len(pieces[-1]) < 200 and len(pieces[-2]) + len(pieces[-1]) <= limit + 200:
            last = pieces.pop()
            pieces[-1] = f"{pieces[-1]}\n\n{last}"
        for piece in pieces:
            chunks.append(Chunk(
                id=f"{Path(doc.path).stem}#{len(chunks)}",
                title=doc.title,
                section=section,
                source=doc.source,
                module=doc.module,
                text=piece,
            ))
    return chunks


def chunk_header(chunk: Chunk) -> str:
    """Context line prepended to every chunk so each one stands on its own."""
    if not chunk.section:
        return chunk.title
    if chunk.section.startswith(chunk.title):
        return chunk.section  # the top heading is usually the page title already
    return f"{chunk.title} > {chunk.section}"


# --- Build ------------------------------------------------------------------

CACHE_FILE = config.ROOT / ".cache" / "embeddings.npz"


def _cache_key(text: str, title: str) -> str:
    raw = f"{config.EMBEDDING_MODEL}|{config.EMBEDDING_DIM}|{title}|{text}"
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()


def _load_cache() -> dict[str, np.ndarray]:
    if not CACHE_FILE.exists():
        return {}
    with np.load(CACHE_FILE) as data:
        return {k: data[k] for k in data.files}


def _save_cache(cache: dict[str, np.ndarray]) -> None:
    CACHE_FILE.parent.mkdir(exist_ok=True)
    tmp = CACHE_FILE.with_name("embeddings.tmp.npz")
    np.savez(tmp, **cache)
    tmp.replace(CACHE_FILE)

def build_index(log=print) -> tuple[int, int]:
    """Chunk every document, embed all chunks and write the index files. Returns (n_chunks, dim)."""
    docs = load_documents()
    if not docs:
        raise SystemExit("No documents found in data/odoo_docs or data/sops.")
    chunks = [c for d in docs for c in chunk_document(d)]
    log(f"{len(docs)} documents -> {len(chunks)} chunks")

    texts = [f"{chunk_header(c)}\n\n{c.text}" for c in chunks]
    titles = [c.title for c in chunks]

    # Embedding cache: free tier allows ~1000 embed requests per day, so a build that stops
    # on quota must resume where it left off instead of starting again.
    cache = _load_cache()
    keys = [_cache_key(t, ti) for t, ti in zip(texts, titles)]
    todo = [i for i, k in enumerate(keys) if k not in cache]
    log(f"{len(texts) - len(todo)} chunks already embedded (cache), {len(todo)} to embed")
    size = config.EMBED_BATCH_SIZE
    for start in range(0, len(todo), size):
        idx = todo[start:start + size]
        vectors = llm.embed([texts[i] for i in idx], "document", [titles[i] for i in idx],
                            retries=config.RETRIES_BUILD)
        for i, v in zip(idx, vectors):
            cache[keys[i]] = v
        _save_cache(cache)
        log(f"  embedded {min(start + size, len(todo))}/{len(todo)}")
    matrix = np.vstack([cache[k] for k in keys]).astype(np.float32)
    if matrix.shape[0] != len(chunks):
        raise RuntimeError(f"Embedding count {matrix.shape[0]} does not match chunk count {len(chunks)}")

    config.INDEX_DIR.mkdir(parents=True, exist_ok=True)
    # Write to temp files first so a failed run never leaves a half-written index.
    tmp_npy = config.EMBEDDINGS_FILE.with_suffix(".tmp.npy")
    tmp_json = config.CHUNKS_FILE.with_suffix(".tmp.json")
    np.save(tmp_npy, matrix)
    meta = {
        "embedding_model": config.EMBEDDING_MODEL,
        "dimension": int(matrix.shape[1]),
        "chunks": [asdict(c) for c in chunks],
    }
    tmp_json.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp_npy.replace(config.EMBEDDINGS_FILE)
    tmp_json.replace(config.CHUNKS_FILE)
    return len(chunks), int(matrix.shape[1])
