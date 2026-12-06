from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
CACHE_PATH = ROOT / "data" / "cache" / "llm_cache.jsonl"

load_dotenv(ROOT / ".env")


def detect_llm_model() -> Optional[str]:
    explicit = os.getenv("LLM_MODEL", "").strip()
    if explicit and explicit != "...":
        return explicit
    for env_key, model_name in [
        ("GEMINI_API_KEY", "gemini/gemini-2.0-flash"),
        ("OPENAI_API_KEY", "gpt-4o-mini"),
        ("ANTHROPIC_API_KEY", "claude-3-5-haiku-latest"),
    ]:
        val = os.getenv(env_key, "").strip()
        if val and not val.startswith("your_") and val != "...":
            return model_name
    return None


def _load_cache() -> dict[str, str]:
    cache: dict[str, str] = {}
    if not CACHE_PATH.exists():
        return cache
    with CACHE_PATH.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
                cache[row["key"]] = row["response"]
            except Exception:
                continue
    return cache


def _append_cache(key: str, model: str, response: str) -> None:
    CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
    with CACHE_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"key": key, "model": model, "response": response}, ensure_ascii=False) + "\n")


def cached_llm_call(
    prompt: str,
    system_tag: str = "default",
    model: Optional[str] = None,
    use_cache: bool = True,
    max_tokens: int = 350,
) -> Optional[str]:
    """Call configured LLM with local JSONL response caching; returns None if unavailable."""
    model_name = model or detect_llm_model()
    if not model_name:
        return None

    digest = hashlib.sha256(f"{model_name}::{system_tag}::{prompt}".encode("utf-8")).hexdigest()
    if use_cache:
        cache = _load_cache()
        if digest in cache:
            return cache[digest]

    try:
        import litellm

        resp = litellm.completion(
            model=model_name,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.0,
            max_tokens=max_tokens,
        )
        text = (resp.choices[0].message.content or "").strip()
        if text and use_cache:
            _append_cache(digest, model_name, text)
        return text or None
    except Exception:
        return None
