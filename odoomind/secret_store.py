"""Read settings from env vars, Streamlit secrets or the local .streamlit/secrets.toml (in that order)."""

from __future__ import annotations

import os
import tomllib
from functools import lru_cache

from . import config


@lru_cache(maxsize=1)
def _local_file() -> dict:
    path = config.ROOT / ".streamlit" / "secrets.toml"
    if not path.exists():
        return {}
    with path.open("rb") as fh:
        return tomllib.load(fh)


def get_secret(name: str, default: str | None = None) -> str | None:
    value = os.environ.get(name)
    if value:
        return value
    try:
        import streamlit as st

        value = st.secrets.get(name)  # raises if no secrets file exists
        if value:
            return str(value)
    except Exception:
        pass
    value = _local_file().get(name)
    return str(value) if value else default
