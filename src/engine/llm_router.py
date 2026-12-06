from __future__ import annotations

import hashlib
import json
import logging
import os
import sqlite3
import urllib.request
from pathlib import Path
from typing import Any, Optional, TypeVar
from dotenv import load_dotenv
from pydantic import BaseModel

ROOT = Path(__file__).resolve().parents[2]
CACHE_DB_PATH = ROOT / "data" / "cache" / "cache.db"

load_dotenv(ROOT / ".env")

logger = logging.getLogger(__name__)
TModel = TypeVar("TModel", bound=BaseModel)


def _get_conn() -> sqlite3.Connection:
    CACHE_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(CACHE_DB_PATH, timeout=30.0)
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS kv_cache (
            cache_key TEXT PRIMARY KEY,
            namespace TEXT NOT NULL,
            model TEXT,
            value_json TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
    )
    return conn


def _completion_kwargs(model_name: str, extra_body: Optional[dict[str, Any]] = None) -> dict[str, Any]:
    merged: dict[str, Any] = dict(extra_body) if extra_body else {}
    if model_name.startswith("ollama_chat/") or model_name.startswith("ollama/"):
        options = dict(merged.get("options") or {})
        options.setdefault("num_ctx", 2048)
        merged["options"] = options
        merged.setdefault("keep_alive", "30m")
    return {"extra_body": merged} if merged else {}


def cache_get(namespace: str, key: str) -> Optional[Any]:
    cache_key = f"{namespace}:{key}"
    conn: Optional[sqlite3.Connection] = None
    try:
        conn = _get_conn()
        with conn:
            row = conn.execute(
                "SELECT value_json FROM kv_cache WHERE cache_key = ? AND namespace = ?",
                (cache_key, namespace),
            ).fetchone()
        return json.loads(row[0]) if row else None
    except Exception as exc:
        logger.warning("SQLite cache_get failed (%s): %s", namespace, exc)
        return None
    finally:
        if conn is not None:
            conn.close()


def cache_set(namespace: str, key: str, value: Any, model: str = "") -> None:
    cache_key = f"{namespace}:{key}"
    payload = json.dumps(value, ensure_ascii=False)
    conn: Optional[sqlite3.Connection] = None
    try:
        conn = _get_conn()
        with conn:
            conn.execute(
                """
                INSERT OR REPLACE INTO kv_cache (cache_key, namespace, model, value_json)
                VALUES (?, ?, ?, ?)
                """,
                (cache_key, namespace, model, payload),
            )
    except Exception as exc:
        logger.warning("SQLite cache_set failed (%s): %s", namespace, exc)
    finally:
        if conn is not None:
            conn.close()


def detect_llm_model() -> Optional[str]:
    explicit = os.getenv("LLM_MODEL", "").strip()
    if explicit and explicit != "...":
        return explicit

    if os.getenv("OLLAMA_API_BASE", "").strip():
        return "ollama_chat/qwen2.5:7b"
    try:
        with urllib.request.urlopen("http://localhost:11434/api/tags", timeout=1):
            return "ollama_chat/qwen2.5:7b"
    except Exception:
        pass

    for env_key, model_name in [
        ("GEMINI_API_KEY", "gemini/gemini-2.0-flash"),
        ("OPENAI_API_KEY", "gpt-4o-mini"),
        ("ANTHROPIC_API_KEY", "claude-3-5-haiku-latest"),
    ]:
        val = os.getenv(env_key, "").strip()
        if val and not val.startswith("your_") and val != "...":
            return model_name
    return None


def cached_llm_call(
    prompt: str,
    system_tag: str = "default",
    model: Optional[str] = None,
    use_cache: bool = True,
    max_tokens: int = 350,
    extra_body: Optional[dict[str, Any]] = None,
) -> Optional[str]:
    """Call configured LLM with local SQLite response caching; returns None if unavailable."""
    model_name = model or detect_llm_model()
    if not model_name:
        return None

    digest = hashlib.sha256(f"{model_name}::{system_tag}::{prompt}".encode("utf-8")).hexdigest()
    if use_cache:
        cached = cache_get("llm", digest)
        if isinstance(cached, str):
            return cached

    try:
        import litellm

        resp = litellm.completion(
            model=model_name,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.0,
            max_tokens=max_tokens,
            **_completion_kwargs(model_name, extra_body),
        )
        text = (resp.choices[0].message.content or "").strip()
        if text and use_cache:
            cache_set("llm", digest, text, model=model_name)
        return text or None
    except Exception as exc:
        logger.warning("cached_llm_call failed (%s): %s", model_name, exc)
        return None


def cached_structured_llm_call(
    prompt: str,
    response_model: type[TModel],
    system_tag: str = "structured",
    model: Optional[str] = None,
    use_cache: bool = True,
    max_tokens: int = 800,
    extra_body: Optional[dict[str, Any]] = None,
) -> Optional[TModel]:
    """Call configured LLM with Pydantic structured output and SQLite caching."""
    model_name = model or detect_llm_model()
    if not model_name:
        return None

    digest = hashlib.sha256(
        f"{model_name}::{system_tag}::{response_model.__name__}::{prompt}".encode("utf-8")
    ).hexdigest()
    if use_cache:
        cached_json = cache_get("llm_structured", digest)
        if isinstance(cached_json, str):
            try:
                return response_model.model_validate_json(cached_json)
            except Exception as exc:
                logger.warning("Corrupt structured cache entry (%s): %s", response_model.__name__, exc)

    try:
        import litellm

        resp = litellm.completion(
            model=model_name,
            messages=[{"role": "user", "content": prompt}],
            response_format=response_model,
            temperature=0.0,
            max_tokens=max_tokens,
            **_completion_kwargs(model_name, extra_body),
        )
        content = (resp.choices[0].message.content or "").strip()
        validated = response_model.model_validate_json(content)
        if use_cache:
            cache_set("llm_structured", digest, validated.model_dump_json(), model=model_name)
        return validated
    except Exception as exc:
        logger.warning("cached_structured_llm_call failed (%s): %s", model_name, exc)
        return None
