"""
llm.py — the LLM client used at query time (answer.py).

Talks to a local Ollama server. Model and host come from the project's .env
(LLM_MODEL, OLLAMA_HOST) unless given explicitly. Temperature 0 and a fixed seed
make runs repeatable.

    LLM_MODEL=qwen2.5:7b
    OLLAMA_HOST=http://localhost:11434
"""
from __future__ import annotations

import json
import os
import socket
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def _env(name: str, default: str) -> str:
    try:
        from dotenv import load_dotenv
        load_dotenv(ROOT / ".env")
    except ImportError:
        pass
    val = os.environ.get(name, "").strip()
    return val if val and val != "API_KEY" else default


class LLMError(Exception):
    pass


class Ollama:
    def __init__(self, model: str | None = None, host: str | None = None, num_ctx: int = 8192,
                 timeout: int = 900, num_predict: int = 1024):
        m = model or _env("LLM_MODEL", "qwen2.5:7b")
        for prefix in ("ollama_chat/", "ollama/"):            # LiteLLM-style names -> plain Ollama name
            if m.startswith(prefix):
                m = m[len(prefix):]
        self.model = m
        self.host = (host or _env("OLLAMA_HOST", "http://localhost:11434")).rstrip("/")
        self.num_ctx, self.timeout, self.num_predict = num_ctx, timeout, num_predict

    def chat(self, messages: list[dict], schema: dict | None = None, num_predict: int | None = None) -> str:
        body = {"model": self.model, "messages": messages, "stream": False, "keep_alive": "60m",
                "options": {"temperature": 0, "seed": 42, "num_ctx": self.num_ctx,
                            "num_predict": num_predict or self.num_predict}}
        if schema is not None:
            body["format"] = schema
        req = urllib.request.Request(f"{self.host}/api/chat", data=json.dumps(body).encode("utf-8"),
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                return json.loads(r.read().decode("utf-8"))["message"]["content"]
        except (socket.timeout, TimeoutError) as e:
            raise LLMError(f"no answer within {self.timeout}s") from e
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")[:300]
            if e.code == 404:
                sys.exit(f"Ollama is running but has no model '{self.model}' ({detail}). "
                         f"Check `ollama list` and LLM_MODEL in .env (or pass --model).")
            raise LLMError(f"Ollama HTTP {e.code}: {detail}") from e
        except urllib.error.URLError as e:
            if isinstance(e.reason, (socket.timeout, TimeoutError)):
                raise LLMError(f"no answer within {self.timeout}s") from e
            sys.exit(f"Cannot reach Ollama at {self.host} ({e}). Is Ollama running?")

    def chat_json(self, messages: list[dict], schema: dict, num_predict: int | None = None) -> dict:
        raw = self.chat(messages, schema, num_predict)
        try:
            return json.loads(raw)
        except json.JSONDecodeError as e:
            raise LLMError(f"invalid JSON from model: {e}") from e