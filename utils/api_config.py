"""Shared RapidAPI configuration. Never hardcode credentials in source files."""

import os
from typing import Dict, Optional

RAPIDAPI_HOST = "cricbuzz-cricket.p.rapidapi.com"
BASE_URL = f"https://{RAPIDAPI_HOST}"


def get_api_key() -> Optional[str]:
    """Read the environment first, then local/hosted Streamlit secrets."""
    key = os.environ.get("RAPIDAPI_KEY", "").strip()
    if key:
        return key

    try:
        import streamlit as st
        key = st.secrets.get("RAPIDAPI_KEY", "")
    except (ImportError, FileNotFoundError, KeyError):
        return None
    except Exception:
        # Invalid/unavailable secrets must not break offline dashboard pages.
        return None

    return key.strip() if isinstance(key, str) and key.strip() else None


def get_api_headers() -> Optional[Dict[str, str]]:
    """Return headers only when a credential has been configured."""
    key = get_api_key()
    if not key:
        return None
    return {"X-RapidAPI-Key": key, "X-RapidAPI-Host": RAPIDAPI_HOST}
