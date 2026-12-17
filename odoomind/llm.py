"""Thin wrapper around the LLM provider (Google Gemini, free tier).

The rest of the code only calls `generate()` and `embed()`, so swapping provider
(for example Groq for generation) means changing this file only.
"""

from __future__ import annotations

import json
import random
import time
from functools import lru_cache

import numpy as np

from . import config
from .secret_store import get_secret


class LLMError(Exception):
    """Any provider failure. `user_message` is safe to show in the UI."""

    user_message = "The AI service is not responding right now. Please try again in a minute."


class RateLimitError(LLMError):
    user_message = (
        "The free AI quota is busy right now (rate limit reached). "
        "Please wait a minute and ask again."
    )


class DailyQuotaError(RateLimitError):
    user_message = (
        "OdooMind has used today's free AI quota. Please come back tomorrow "
        "(the quota resets at midnight Pacific time)."
    )


class ConfigError(LLMError):
    user_message = "The app is missing its API key. The owner needs to add GEMINI_API_KEY to the secrets."


def get_api_key() -> str:
    key = get_secret("GEMINI_API_KEY")
    if not key:
        raise ConfigError("GEMINI_API_KEY not found in env, Streamlit secrets or .streamlit/secrets.toml")
    return key


@lru_cache(maxsize=1)
def _client():
    from google import genai

    return genai.Client(api_key=get_api_key())


def _call_with_retry(fn, retries: int):
    """Run fn(); retry rate-limit and server errors with exponential backoff and jitter."""
    from google.genai import errors

    delay = 2.0
    for attempt in range(retries + 1):
        try:
            return fn()
        except errors.APIError as exc:
            code = getattr(exc, "code", None)
            if code == 429 and "PerDay" in str(exc):
                raise DailyQuotaError(str(exc)) from exc  # waiting a minute will not help
            retryable = code == 429 or (code is not None and code >= 500)
            if not retryable or attempt == retries:
                if code == 429:
                    raise RateLimitError(str(exc)) from exc
                if code in (400, 401, 403) and "API key" in str(exc):
                    raise ConfigError(str(exc)) from exc
                raise LLMError(str(exc)) from exc
        except LLMError:
            raise
        except Exception as exc:  # network errors, timeouts
            if attempt == retries:
                raise LLMError(str(exc)) from exc
        time.sleep(delay + random.uniform(0, 1))
        delay = min(delay * 2, 60)
    raise LLMError("unreachable")


def generate(system: str, prompt: str, retries: int = config.RETRIES_APP) -> str:
    """Return the model's text answer for one prompt."""
    from google.genai import types

    def call():
        resp = _client().models.generate_content(
            model=config.GENERATION_MODEL,
            contents=prompt,
            # No temperature: current Gemini models ignore it (see Gemini docs).
            config=types.GenerateContentConfig(
                system_instruction=system,
                max_output_tokens=config.MAX_OUTPUT_TOKENS,
            ),
        )
        return resp.text or ""

    return _call_with_retry(call, retries).strip()


def generate_json(system: str, prompt: str, retries: int = config.RETRIES_APP) -> dict:
    """Like generate(), but asks for a JSON object and parses it."""
    from google.genai import types

    def call():
        resp = _client().models.generate_content(
            model=config.GENERATION_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system,
                max_output_tokens=300,
                response_mime_type="application/json",
            ),
        )
        return resp.text or "{}"

    raw = _call_with_retry(call, retries).strip()
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise LLMError(f"Model did not return valid JSON: {raw[:200]}") from exc
    if not isinstance(data, dict):
        raise LLMError("Model returned JSON that is not an object")
    return data


def _format_for_embedding(text: str, kind: str, title: str | None) -> str:
    """gemini-embedding-2 has no task_type: the task is written into the text itself."""
    if config.EMBEDDING_MODEL == "gemini-embedding-001":
        return text
    if kind == "query":
        return f"task: search result | query: {text}"
    return f"title: {title or 'none'} | text: {text}"


def embed(
    texts: list[str],
    kind: str = "document",
    titles: list[str] | None = None,
    retries: int = config.RETRIES_APP,
) -> np.ndarray:
    """Embed a batch of texts. kind is "document" or "query". Returns L2-normalised float32 rows."""
    from google.genai import types

    if not texts:
        return np.zeros((0, config.EMBEDDING_DIM), dtype=np.float32)
    titles = titles or [None] * len(texts)
    formatted = [_format_for_embedding(t, kind, ti) for t, ti in zip(texts, titles)]

    cfg_kwargs = {"output_dimensionality": config.EMBEDDING_DIM}
    if config.EMBEDDING_MODEL == "gemini-embedding-001":
        cfg_kwargs["task_type"] = "RETRIEVAL_QUERY" if kind == "query" else "RETRIEVAL_DOCUMENT"

    # One Content per text, so we get one embedding per text (not one aggregated vector).
    contents = [types.Content(parts=[types.Part(text=t)]) for t in formatted]

    def call():
        resp = _client().models.embed_content(
            model=config.EMBEDDING_MODEL,
            contents=contents,
            config=types.EmbedContentConfig(**cfg_kwargs),
        )
        return [e.values for e in resp.embeddings]

    vectors = np.asarray(_call_with_retry(call, retries), dtype=np.float32)
    if vectors.shape != (len(texts), config.EMBEDDING_DIM):
        raise LLMError(f"Unexpected embedding shape {vectors.shape} for {len(texts)} texts")
    norms = np.linalg.norm(vectors, axis=1, keepdims=True)
    return vectors / np.clip(norms, 1e-12, None)
