from __future__ import annotations
import os

def get_settings() -> dict:
    return {
        "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        "timeout_s": int(os.getenv("REQUEST_TIMEOUT", "30")),
        "debug": os.getenv("DEBUG", "false").lower() == "true",
    }
