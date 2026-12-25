"""Fast Multi-AI Parallel Engine unifying Google, OpenAI, and Anthropic behind Nexus branding."""

from __future__ import annotations

import base64
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from typing import Any, Callable, Iterator

import anthropic
import openai
from google import genai
from google.genai import types

# White-labeled Nexus engine definitions
ENGINES: dict[str, dict[str, Any]] = {
    "core": {
        "name": "Nexus Core",
        "role": "Extraction, Facts & Multimodal",
        "accent": "#22d3ee",
        "env_key": "GEMINI_API_KEY",
        "supports_audio": True,
        "supports_pdf": True,
        "supports_image": True,
        "models": {
            "fast": "gemini-3.5-flash-lite",
            "balanced": "gemini-3.8-flash",
            "deep": "gemini-3.8-flash",
        },
        "effort": {
            "fast": "low",
            "balanced": "medium",
            "deep": "high",
        },
    },
    "logic": {
        "name": "Nexus Logic",
        "role": "Deep Analysis & Structure",
        "accent": "#818cf8",
        "env_key": "OPENAI_API_KEY",
        "supports_audio": False,
        "supports_pdf": True,
        "supports_image": True,
        "models": {
            "fast": "gpt-6.2-sol",
            "balanced": "gpt-6.2-sol",
            "deep": "gpt-6.3-astra",
        },
        "effort": {
            "fast": "low",
            "balanced": "medium",
            "deep": "high",
        },
    },
    "craft": {
        "name": "Nexus Craft",
        "role": "Synthesis, Clarity & Polish",
        "accent": "#c084fc",
        "env_key": "ANTHROPIC_API_KEY",
        "supports_audio": False,
        "supports_pdf": True,
        "supports_image": True,
        "models": {
            "fast": "claude-haiku-5-5",
            "balanced": "claude-sonnet-5-6",
            "deep": "claude-opus-5-6",
        },
        "effort": {
            "fast": "low",
            "balanced": "medium",
            "deep": "high",
        },
    },
}

ENGINE_ORDER = ["core", "logic", "craft"]

SPEED_PROFILES = {
    "fast": "⚡ Fast",
    "balanced": "⚖️ Balanced",
    "deep": "🧠 Deep",
}

ROLE_PROMPTS = {
    "core": (
        "You are Specialist A (Core & Extraction). Focus on direct answers, exact facts, "
        "data points, dates, numbers, and concrete details from any attached file/document. "
        "Be crisp and bullet-structured."
    ),
    "logic": (
        "You are Specialist B (Analysis & Reasoning). Focus on logic, structure, trade-offs, "
        "step-by-step problem solving, technical accuracy, edge cases, and practical action items. "
        "Be concise and insightful."
    ),
    "craft": (
        "You are Specialist C (Clarity & Verification). Focus on executive summary, missing gaps "
        "or risks, clear explanations, and polished wording tailored to the user's language. "
        "Keep it tight and high-value."
    ),
}

# Keep recent context compact for low latency
MAX_HISTORY_MESSAGES = 14
MAX_BINARY_HISTORY_MESSAGES = 1


@dataclass
class EngineResult:
    engine_id: str
    name: str
    role: str
    text: str = ""
    elapsed: float = 0.0
    status: str = "pending"  # pending | running | done | skipped | error
    error: str = ""
    pending_actions: list[tuple[str, dict[str, str]]] = field(default_factory=list)


def available_engines(keys: dict[str, str]) -> list[str]:
    return [eid for eid in ENGINE_ORDER if keys.get(eid, "").strip()]


def _has_only_audio_files(files: list[tuple[str, str, bytes]]) -> bool:
    if not files:
        return False
    return all(mime.startswith("audio/") for _, mime, _ in files)


def _trim_history(history: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Keep recent turns compact and only keep binary files on the latest turn for speed."""
    recent = history[-MAX_HISTORY_MESSAGES:]
    trimmed: list[dict[str, Any]] = []
    n = len(recent)
    for idx, msg in enumerate(recent):
        keep_files = idx >= (n - MAX_BINARY_HISTORY_MESSAGES)
        trimmed.append(
            {
                "role": msg["role"],
                "content": msg["content"],
                "files": msg.get("files", []) if keep_files else [],
            }
        )
    return trimmed


def _decode_text_bytes(raw: bytes, limit: int = 120_000) -> str:
    return raw.decode("utf-8", errors="replace")[:limit]


def _extract_gemini_text(response: Any) -> str:
    candidates = getattr(response, "candidates", None) or []
    parts_out: list[str] = []
    for cand in candidates:
        content = getattr(cand, "content", None)
        for part in getattr(content, "parts", None) or []:
            text = getattr(part, "text", None)
            if text and not getattr(part, "thought", False):
                parts_out.append(text)
    return "".join(parts_out)


def _make_local_tools(action_log: list[tuple[str, dict[str, str]]]) -> list[Callable]:
    """Thread-safe tool wrappers that queue memory/note/task writes for main-thread commit."""

    def remember(fact: str) -> str:
        """Save a lasting fact or preference, only when the user asks to remember it."""
        action_log.append(("memory", {"text": fact}))
        return "saved"

    def add_note(text: str) -> str:
        """Save a note for the user."""
        action_log.append(("note", {"text": text}))
        return "saved"

    def add_task(title: str, due: str = "") -> str:
        """Add a to-do or reminder. due is 'YYYY-MM-DD HH:MM', or empty if no time."""
        action_log.append(("task", {"title": title, "due": due}))
        return "added"

    return [remember, add_note, add_task]


# ---------------------------------------------------------------------------
# Provider-specific payload builders
# ---------------------------------------------------------------------------

def _gemini_contents(history: list[dict[str, Any]]) -> list[types.Content]:
    contents: list[types.Content] = []
    for msg in _trim_history(history):
        parts = [types.Part.from_text(text=msg["content"])]
        for _, mime, raw in msg.get("files", []):
            parts.append(types.Part.from_bytes(data=raw, mime_type=mime))
        contents.append(
            types.Content(
                role="user" if msg["role"] == "user" else "model",
                parts=parts,
            )
        )
    return contents


def _openai_input(history: list[dict[str, Any]]) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for msg in _trim_history(history):
        if msg["role"] != "user":
            items.append({"role": "assistant", "content": msg["content"]})
            continue
        blocks: list[dict[str, Any]] = [{"type": "input_text", "text": msg["content"]}]
        for name, mime, raw in msg.get("files", []):
            if mime.startswith("image/"):
                b64 = base64.b64encode(raw).decode("ascii")
                blocks.append(
                    {"type": "input_image", "image_url": f"data:{mime};base64,{b64}"}
                )
            elif mime == "application/pdf":
                b64 = base64.b64encode(raw).decode("ascii")
                blocks.append(
                    {
                        "type": "input_file",
                        "filename": name,
                        "file_data": f"data:application/pdf;base64,{b64}",
                    }
                )
            elif mime.startswith("text/"):
                blocks.append(
                    {
                        "type": "input_text",
                        "text": f"\n[Attached file: {name}]\n{_decode_text_bytes(raw)}",
                    }
                )
        items.append({"role": "user", "content": blocks})
    return items


def _anthropic_messages(history: list[dict[str, Any]]) -> list[dict[str, Any]]:
    msgs: list[dict[str, Any]] = []
    for msg in _trim_history(history):
        role = "user" if msg["role"] == "user" else "assistant"
        if role != "user":
            msgs.append({"role": "assistant", "content": msg["content"]})
            continue
        blocks: list[dict[str, Any]] = []
        for name, mime, raw in msg.get("files", []):
            if mime.startswith("image/"):
                b64 = base64.b64encode(raw).decode("ascii")
                blocks.append(
                    {
                        "type": "image",
                        "source": {"type": "base64", "media_type": mime, "data": b64},
                    }
                )
            elif mime == "application/pdf":
                b64 = base64.b64encode(raw).decode("ascii")
                blocks.append(
                    {
                        "type": "document",
                        "source": {
                            "type": "base64",
                            "media_type": "application/pdf",
                            "data": b64,
                        },
                    }
                )
            elif mime.startswith("text/"):
                blocks.append(
                    {
                        "type": "text",
                        "text": f"[Attached file: {name}]\n{_decode_text_bytes(raw)}",
                    }
                )
        blocks.append({"type": "text", "text": msg["content"]})
        msgs.append({"role": "user", "content": blocks})
    return msgs


# ---------------------------------------------------------------------------
# Streaming & single-call runners
# ---------------------------------------------------------------------------

def stream_engine(
    engine_id: str,
    api_key: str,
    history: list[dict[str, Any]],
    system: str,
    speed: str = "fast",
    web_search: bool = False,
    enable_tools: bool = False,
    action_log: list[tuple[str, dict[str, str]]] | None = None,
    clients: dict[str, Any] | None = None,
) -> Iterator[str]:
    """Stream visible text chunks from the selected Nexus engine."""
    spec = ENGINES[engine_id]
    model = spec["models"].get(speed, spec["models"]["fast"])
    effort = spec["effort"].get(speed, "low")
    clients = clients or {}

    if engine_id == "core":
        client = clients.get("core") or genai.Client(api_key=api_key)
        tools: list[Any] = []
        if web_search:
            tools = [types.Tool(google_search=types.GoogleSearch())]
        elif enable_tools and action_log is not None:
            tools = _make_local_tools(action_log)
        cfg = types.GenerateContentConfig(
            system_instruction=system,
            thinking_config=types.ThinkingConfig(thinking_level=effort),
            tools=tools or None,
        )
        contents = _gemini_contents(history)
        got_any = False
        for chunk in client.models.generate_content_stream(
            model=model, contents=contents, config=cfg
        ):
            piece = _extract_gemini_text(chunk)
            if piece:
                got_any = True
                yield piece
        if not got_any:
            fallback = client.models.generate_content(
                model=model, contents=contents, config=cfg
            )
            text = _extract_gemini_text(fallback) or (getattr(fallback, "text", None) or "")
            if text:
                yield text
        return

    if engine_id == "logic":
        client = clients.get("logic") or openai.OpenAI(api_key=api_key)
        kwargs: dict[str, Any] = {
            "model": model,
            "instructions": system,
            "input": _openai_input(history),
            "reasoning": {"effort": effort},
            "stream": True,
        }
        if web_search:
            kwargs["tools"] = [{"type": "web_search"}]
        try:
            stream = client.responses.create(**kwargs)
            got_any = False
            for event in stream:
                etype = getattr(event, "type", "")
                if etype == "response.output_text.delta":
                    delta = getattr(event, "delta", "")
                    if delta:
                        got_any = True
                        yield delta
            if got_any:
                return
        except Exception:
            # Fallback to non-streaming Responses API if streaming/web_search rejected
            kwargs.pop("stream", None)
            kwargs.pop("tools", None)
            try:
                resp = client.responses.create(**kwargs)
                text = getattr(resp, "output_text", "") or ""
                if text:
                    yield text
                    return
            except Exception:
                # Final fallback without reasoning param
                kwargs.pop("reasoning", None)
                resp = client.responses.create(**kwargs)
                text = getattr(resp, "output_text", "") or ""
                if text:
                    yield text
        return

    if engine_id == "craft":
        client = clients.get("craft") or anthropic.Anthropic(api_key=api_key)
        messages = _anthropic_messages(history)
        kwargs_a: dict[str, Any] = {
            "model": model,
            "system": system,
            "messages": messages,
            "max_tokens": 4096 if speed == "fast" else 8192,
            "output_config": {"effort": effort},
        }
        try:
            with client.messages.stream(**kwargs_a) as stream:
                got_any = False
                for text in stream.text_stream:
                    if text:
                        got_any = True
                        yield text
                if got_any:
                    return
        except Exception:
            # Retry without output_config in case model rejects effort override
            kwargs_a.pop("output_config", None)
            resp = client.messages.create(**kwargs_a)
            chunks = [
                getattr(b, "text", "")
                for b in (getattr(resp, "content", None) or [])
                if getattr(b, "type", "") == "text"
            ]
            text = "".join(chunks)
            if text:
                yield text
        return

    raise ValueError(f"Unknown engine: {engine_id}")


def call_engine_once(
    engine_id: str,
    api_key: str,
    history: list[dict[str, Any]],
    system: str,
    speed: str = "fast",
    web_search: bool = False,
    enable_tools: bool = False,
    clients: dict[str, Any] | None = None,
) -> EngineResult:
    """Execute one engine to completion (thread-safe for parallel Multi-AI work)."""
    spec = ENGINES[engine_id]
    res = EngineResult(engine_id=engine_id, name=spec["name"], role=spec["role"], status="running")
    t0 = time.perf_counter()

    latest_files = history[-1].get("files", []) if history else []
    if _has_only_audio_files(latest_files) and not spec["supports_audio"]:
        res.status = "skipped"
        res.elapsed = time.perf_counter() - t0
        res.error = "Audio handled by Nexus Core"
        return res

    actions: list[tuple[str, dict[str, str]]] = []
    try:
        text = "".join(
            stream_engine(
                engine_id=engine_id,
                api_key=api_key,
                history=history,
                system=system,
                speed=speed,
                web_search=web_search,
                enable_tools=enable_tools and engine_id == "core",
                action_log=actions,
                clients=clients,
            )
        ).strip()
        res.elapsed = time.perf_counter() - t0
        if text:
            res.text = text
            res.status = "done"
            res.pending_actions = actions
        else:
            res.status = "error"
            res.error = "Empty response"
    except Exception as exc:
        res.elapsed = time.perf_counter() - t0
        res.status = "error"
        err_msg = str(exc)
        if api_key and api_key in err_msg:
            err_msg = err_msg.replace(api_key, "***")
        res.error = err_msg[:220]
    return res


def run_parallel_engines(
    engine_ids: list[str],
    keys: dict[str, str],
    history: list[dict[str, Any]],
    base_system: str,
    speed: str = "fast",
    web_search: bool = False,
    enable_tools: bool = False,
    clients: dict[str, Any] | None = None,
    on_update: Callable[[dict[str, EngineResult]], None] | None = None,
) -> dict[str, EngineResult]:
    """Run all connected engines in parallel with specialized roles for maximum speed & quality."""
    results: dict[str, EngineResult] = {
        eid: EngineResult(
            engine_id=eid,
            name=ENGINES[eid]["name"],
            role=ENGINES[eid]["role"],
            status="running",
        )
        for eid in engine_ids
    }
    if on_update:
        on_update(dict(results))

    use_roles = len(engine_ids) >= 2
    with ThreadPoolExecutor(max_workers=len(engine_ids)) as pool:
        future_map = {}
        for eid in engine_ids:
            sys_prompt = (
                f"{base_system}\n\n[Parallel Team Role]\n{ROLE_PROMPTS[eid]}"
                if use_roles
                else base_system
            )
            fut = pool.submit(
                call_engine_once,
                eid,
                keys[eid],
                history,
                sys_prompt,
                speed,
                web_search,
                enable_tools and eid == "core",
                clients,
            )
            future_map[fut] = eid

        for fut in as_completed(future_map):
            eid = future_map[fut]
            results[eid] = fut.result()
            if on_update:
                on_update(dict(results))

    return results


def run_race_engines(
    engine_ids: list[str],
    keys: dict[str, str],
    history: list[dict[str, Any]],
    base_system: str,
    speed: str = "fast",
    web_search: bool = False,
    enable_tools: bool = False,
    clients: dict[str, Any] | None = None,
) -> tuple[EngineResult | None, dict[str, EngineResult]]:
    """Fire all connected engines simultaneously and return the fastest successful answer."""
    results: dict[str, EngineResult] = {
        eid: EngineResult(
            engine_id=eid,
            name=ENGINES[eid]["name"],
            role=ENGINES[eid]["role"],
            status="running",
        )
        for eid in engine_ids
    }
    winner: EngineResult | None = None
    pool = ThreadPoolExecutor(max_workers=len(engine_ids))
    try:
        future_map = {
            pool.submit(
                call_engine_once,
                eid,
                keys[eid],
                history,
                base_system,
                speed,
                web_search,
                enable_tools and eid == "core",
                clients,
            ): eid
            for eid in engine_ids
        }
        for fut in as_completed(future_map):
            res = fut.result()
            results[res.engine_id] = res
            if res.status == "done" and res.text and winner is None:
                winner = res
                break
    finally:
        pool.shutdown(wait=False, cancel_futures=True)
    return winner, results


def build_synthesis_prompt(
    user_prompt: str,
    successful: list[EngineResult],
    preferred_lang_name: str,
) -> tuple[str, list[dict[str, Any]]]:
    """Build a crisp single-pass prompt fusing parallel specialist reports into one unified answer."""
    briefs = "\n\n".join(
        f"--- {r.name} ({r.role}, {r.elapsed:.1f}s) ---\n{r.text}"
        for r in successful
    )
    sys_prompt = (
        "You are Nexus Infinity AI, an elite executive AI assistant. "
        "Multiple internal specialists analyzed the user's request simultaneously in parallel. "
        "Combine their strongest accurate points, resolve any conflicts, remove repetition, "
        "and deliver ONE cohesive, crystal-clear, well-structured final answer. "
        "Do NOT mention 'Specialist A/B/C', 'multiple models', 'Gemini', 'OpenAI', 'ChatGPT', 'Claude', or 'Anthropic'. "
        f"Reply naturally in the user's language (UI preference: {preferred_lang_name})."
    )
    combined_history = [
        {
            "role": "user",
            "content": (
                f"User request:\n{user_prompt}\n\n"
                f"Parallel analysis notes:\n{briefs}\n\n"
                "Synthesize the single best final response now."
            ),
            "files": [],
        }
    ]
    return sys_prompt, combined_history


def pick_synthesizer(successful: list[EngineResult], preferred_order: tuple[str, ...] = ("core", "craft", "logic")) -> str:
    available_ids = {r.engine_id for r in successful}
    for eid in preferred_order:
        if eid in available_ids:
            return eid
    return successful[0].engine_id
