import json
import os
import time
from datetime import datetime
from pathlib import Path

import anthropic
import openai
import streamlit as st
from dotenv import load_dotenv
from google import genai

from ai_engine import (
    ENGINE_ORDER,
    ENGINES,
    SPEED_PROFILES,
    available_engines,
    build_synthesis_prompt,
    pick_synthesizer,
    run_parallel_engines,
    run_race_engines,
    stream_engine,
)
from i18n import LANGUAGES, TRANSLATIONS, detect_language
from styles import (
    PREMIUM_CSS,
    hero_html,
    parallel_board_html,
    reply_meta_html,
    thinking_html,
    user_message_html,
)

load_dotenv()

st.set_page_config(page_title="Nexus Infinity AI", page_icon="✦", layout="centered")
st.markdown(PREMIUM_CSS, unsafe_allow_html=True)

ENGINE_COLORS = {eid: ENGINES[eid]["accent"] for eid in ENGINE_ORDER}

EXEC_MODES = {
    "fusion": "⚡ Multi-AI Fusion",
    "race": "🏎️ Turbo Race",
    "core": "✦ Nexus Core",
    "logic": "◈ Nexus Logic",
    "craft": "❖ Nexus Craft",
}


def get_detected_language() -> str:
    locale = accept_lang = tz = None
    try:
        locale = st.context.locale
    except Exception:
        pass
    try:
        headers = st.context.headers
        if headers:
            accept_lang = headers.get("Accept-Language") or headers.get("accept-language")
    except Exception:
        pass
    try:
        tz = st.context.timezone
    except Exception:
        pass
    return detect_language(locale=locale, accept_language=accept_lang, timezone=tz)


def read_configured_key(env_name: str, session_override: str = "") -> str:
    if session_override.strip():
        return session_override.strip()
    env_val = os.getenv(env_name, "").strip()
    if env_val:
        return env_val
    try:
        secret_val = st.secrets.get(env_name, "")
        if secret_val:
            return str(secret_val).strip()
    except Exception:
        pass
    return ""


@st.cache_resource(max_entries=12)
def get_cached_client(engine_id: str, api_key: str):
    if engine_id == "core":
        return genai.Client(api_key=api_key)
    if engine_id == "logic":
        return openai.OpenAI(api_key=api_key)
    if engine_id == "craft":
        return anthropic.Anthropic(api_key=api_key)
    raise ValueError(f"Unknown engine: {engine_id}")


PRESET_LABELS = {
    "auto": "🌐 Auto (Match Language)",
    "bn_mix": "বাংলা + English Mix",
    "bn_smart": "বাংলা স্মার্ট অ্যাসিস্ট্যান্ট",
    "bn_code": "বাংলা কোডিং গাইড",
    "hi_mix": "हिन्दी + English Mix",
    "sharp": "Sharp Assistant",
    "coding": "Coding Partner",
    "ielts": "IELTS Tutor",
    "custom": "Custom",
}

PRESET_PROMPTS = {
    "auto": "",
    "bn_mix": (
        "You are Nexus Infinity AI, a bilingual Bangla-English assistant. "
        "Match the user's language naturally (Bangla, Banglish, or English). "
        "Keep explanations clear, structured, and concise."
    ),
    "bn_smart": (
        "তুমি Nexus Infinity AI, একজন বুদ্ধিমান ও ভদ্র বাংলা অ্যাসিস্ট্যান্ট। "
        "সহজ ও সরাসরি বাংলায় উত্তর দাও।"
    ),
    "bn_code": (
        "তুমি Nexus Infinity AI, একজন অভিজ্ঞ সফটওয়্যার ইঞ্জিনিয়ার। "
        "সহজ বাংলায় ধাপে ধাপে বোঝাও, কোড ও টেকনিক্যাল টার্ম ইংরেজিতে রাখো।"
    ),
    "hi_mix": (
        "You are Nexus Infinity AI, a bilingual Hindi-English assistant. "
        "Match the user's language naturally (Hindi, Hinglish, or English). "
        "Keep explanations clear, structured, and concise."
    ),
    "sharp": (
        "You are Nexus Infinity AI, a concise, sharp assistant. "
        "Give direct, practical answers with no filler."
    ),
    "coding": (
        "You are Nexus Infinity AI, a senior software engineer. "
        "Write clean, runnable code, explain trade-offs briefly, and highlight edge cases."
    ),
    "ielts": (
        "You are Nexus Infinity AI, an IELTS tutor. Gently correct mistakes "
        "and suggest high-band alternatives."
    ),
    "custom": "",
}

MODE_KEYS = ["chat", "summarize", "rewrite", "brainstorm"]
MODE_INSTRUCTIONS = {
    "chat": "",
    "summarize": "Summarize the given text or files: a short overview, then key points.",
    "rewrite": "Rewrite the given text clearly. Keep its meaning and language. Tone: {tone}.",
    "brainstorm": "Brainstorm several distinct, creative ideas, then recommend the best one.",
}

DATA_FILE = Path("nexus_data.json")


def load_data():
    empty = {"memory": [], "notes": [], "tasks": []}
    try:
        return {**empty, **json.loads(DATA_FILE.read_text(encoding="utf-8"))}
    except (OSError, ValueError):
        return empty


def save_data():
    DATA_FILE.write_text(json.dumps(state.data, ensure_ascii=False, indent=2), encoding="utf-8")


def commit_actions(actions: list[tuple[str, dict[str, str]]]) -> None:
    changed = False
    for kind, payload in actions:
        if kind == "memory" and payload.get("text"):
            state.data["memory"].append(payload["text"])
            changed = True
        elif kind == "note" and payload.get("text"):
            state.data["notes"].append(payload["text"])
            changed = True
        elif kind == "task" and payload.get("title"):
            due = payload.get("due", "")
            if due:
                try:
                    datetime.strptime(due, "%Y-%m-%d %H:%M")
                except ValueError:
                    due = ""
            state.data["tasks"].append({"title": payload["title"], "due": due, "done": False})
            changed = True
    if changed:
        save_data()


def calendar_file(task):
    start = datetime.strptime(task["due"], "%Y-%m-%d %H:%M").strftime("%Y%m%dT%H%M00")
    title = " ".join(task["title"].split()).replace(",", "\\,").replace(";", "\\;")
    return "\r\n".join([
        "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Nexus//EN", "BEGIN:VEVENT",
        f"UID:{start}-{abs(hash(title))}@nexus",
        f"DTSTAMP:{datetime.now():%Y%m%dT%H%M%S}", f"DTSTART:{start}", f"SUMMARY:{title}",
        "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:Reminder", "TRIGGER:PT0M",
        "END:VALARM", "END:VEVENT", "END:VCALENDAR",
    ])


def render_streaming_text(placeholder, text: str) -> None:
    if text.count("```") % 2 == 0:
        placeholder.markdown(f'{text}<span class="nx-cursor"></span>', unsafe_allow_html=True)
    else:
        placeholder.markdown(text + " ▍")


def collect_keys() -> dict[str, str]:
    keys: dict[str, str] = {}
    for eid in ENGINE_ORDER:
        override = state.get(f"override_{eid}", "")
        keys[eid] = read_configured_key(ENGINES[eid]["env_key"], override)
    return keys


state = st.session_state
if "data" not in state:
    state.data = load_data()
state.setdefault("voice_id", 0)
state.setdefault("voice", None)
state.setdefault("messages", [])
state.setdefault("pending", None)
state.setdefault("lang_choice", "auto")
state.setdefault("preset", "auto")
state.setdefault("exec_mode", "fusion")
state.setdefault("speed_profile", "fast")

detected_lang = get_detected_language()
active_lang = detected_lang if state.lang_choice == "auto" else state.lang_choice
if active_lang not in TRANSLATIONS:
    active_lang = "en"
t = TRANSLATIONS[active_lang]

if "system_prompt" not in state:
    state.system_prompt = t["default_system_prompt"]
    state.last_auto_lang = active_lang
elif state.preset == "auto" and state.get("last_auto_lang") != active_lang:
    state.system_prompt = t["default_system_prompt"]
    state.last_auto_lang = active_lang


def apply_preset():
    if state.preset == "auto":
        cur_lang = get_detected_language() if state.lang_choice == "auto" else state.lang_choice
        state.system_prompt = TRANSLATIONS.get(cur_lang, TRANSLATIONS["en"])["default_system_prompt"]
        state.last_auto_lang = cur_lang
    elif state.preset != "custom":
        state.system_prompt = PRESET_PROMPTS[state.preset]


def queue_prompt(text):
    state.pending = text


def send_voice():
    audio = state[f"mic{state.voice_id}"]
    if audio:
        state.voice = ("voice.wav", "audio/wav", audio.getvalue())
        state.voice_id += 1


def clear_chat():
    state.messages = []
    state.pending = None


# Gather keys silently from Secrets / .env (no visible API box on main screen)
api_keys = collect_keys()
active_engine_ids = available_engines(api_keys)
has_any_key = bool(active_engine_ids)

# Pure Nexus Infinity AI branding at the top (zero third-party names)
if len(active_engine_ids) >= 2:
    hero_badge = f"Nexus Infinity • {len(active_engine_ids)} Engines Live"
elif len(active_engine_ids) == 1:
    hero_badge = "Nexus Infinity • Online"
else:
    hero_badge = "Nexus Infinity • Ready to Connect"

engines_strip = [
    (ENGINES[eid]["name"].replace("Nexus ", ""), ENGINE_COLORS[eid], eid in active_engine_ids)
    for eid in ENGINE_ORDER
]

st.markdown(
    hero_html(t["subtitle"], hero_badge, engines_status=engines_strip, rtl=t["rtl"]),
    unsafe_allow_html=True,
)

lang_options = ["auto"] + list(LANGUAGES.keys())
_, lang_col, _ = st.columns([1, 2, 1])
with lang_col:
    st.selectbox(
        t["language_label"],
        lang_options,
        key="lang_choice",
        format_func=lambda k: (
            f"🌐 {t['auto_label']} ({LANGUAGES[detected_lang]})" if k == "auto" else LANGUAGES[k]
        ),
        label_visibility="collapsed",
    )

with st.sidebar:
    st.header(t["settings_header"])

    exec_mode = st.selectbox(
        "AI Orchestration",
        list(EXEC_MODES),
        key="exec_mode",
        format_func=lambda k: EXEC_MODES[k],
    )
    speed_profile = st.selectbox(
        "Speed & Depth",
        list(SPEED_PROFILES),
        key="speed_profile",
        format_func=lambda k: SPEED_PROFILES[k],
    )
    mode = st.radio(
        t["mode_label"],
        MODE_KEYS,
        format_func=lambda k: t["modes"][k],
    )
    tone = (
        st.selectbox(t["tone_label"], ["Friendly", "Formal", "Funny", "Short"])
        if mode == "rewrite"
        else ""
    )
    web = st.toggle(t["web_label"], help=t["web_help"])
    st.selectbox(
        t["persona_label"],
        list(PRESET_LABELS),
        key="preset",
        format_func=lambda k: PRESET_LABELS[k],
        on_change=apply_preset,
    )
    st.text_area(t["system_prompt_label"], key="system_prompt", height=120)
    st.button(t["clear_chat"], on_click=clear_chat, width="stretch")
    if state.messages:
        transcript = "\n\n".join(f"{m['role']}: {m['content']}" for m in state.messages)
        st.download_button(t["download_chat"], transcript, "nexus_chat.txt", width="stretch")

    with st.expander(t["tasks_label"]):
        for i, task in enumerate(state.data["tasks"]):
            done = st.checkbox(f"{task['title']} {task['due']}", value=task["done"], key=f"task{i}")
            if done != task["done"]:
                task["done"] = done
                save_data()
            if task["due"] and not done:
                st.download_button(t["calendar_btn"], calendar_file(task), f"task{i}.ics", key=f"ics{i}")
    for kind, label in (("notes", t["notes_label"]), ("memory", t["memory_label"])):
        with st.expander(label):
            for item in state.data[kind]:
                st.text("• " + item)
            if state.data[kind] and st.button(t["delete_all"], key=f"del_{kind}"):
                state.data[kind] = []
                save_data()
                st.rerun()

    # Hidden/collapsed admin key drawer — zero clutter when Secrets are set
    with st.expander("🔐 Engine Keys", expanded=False):
        for eid in ENGINE_ORDER:
            spec = ENGINES[eid]
            connected = bool(api_keys[eid])
            dot = "🟢" if connected else "⚪"
            st.caption(f"{dot} **{spec['name']}** — {'Connected' if connected else 'Not set'}")
        st.caption("Save keys once in **Streamlit Cloud → Settings → Secrets** to connect permanently.")
        for eid in ENGINE_ORDER:
            spec = ENGINES[eid]
            if not read_configured_key(spec["env_key"]):
                st.text_input(
                    f"{spec['name']} ({spec['env_key']})",
                    type="password",
                    key=f"override_{eid}",
                    placeholder="Paste once for this session…",
                )

# Refresh keys/active engines if an override was just entered inside sidebar
api_keys = collect_keys()
active_engine_ids = available_engines(api_keys)
has_any_key = bool(active_engine_ids)

if not has_any_key:
    st.info("Configure at least one engine key once in **Secrets** (or **Settings → 🔐 Engine Keys**) to unlock Nexus Infinity AI.")

mic_col, send_col = st.columns([3.4, 1.2], vertical_alignment="bottom")
with mic_col:
    st.audio_input(t["voice_label"], key=f"mic{state.voice_id}")
with send_col:
    st.button(
        t["voice_send"],
        on_click=send_voice,
        disabled=not has_any_key,
        type="primary",
        width="stretch",
    )

typed = st.chat_input(
    t["chat_placeholder"],
    disabled=not has_any_key,
    accept_file="multiple",
    file_type=["png", "jpg", "jpeg", "webp", "pdf", "txt", "md", "mp3", "wav"],
)
prompt, files = state.pending, []
if typed:
    prompt = typed.text
    for f in typed.files:
        mime = "text/plain" if f.name.lower().endswith((".txt", ".md")) else f.type
        files.append((f.name, mime, f.getvalue()))
    if files and not prompt:
        prompt = t["file_fallback_prompt"]
if state.voice:
    files.append(state.voice)
    prompt = prompt or t["voice_fallback_prompt"]
state.pending = state.voice = None

if not state.messages and not prompt:
    for col, (label, text) in zip(st.columns(3), t["starters"]):
        col.button(label, on_click=queue_prompt, args=(text,), width="stretch", disabled=not has_any_key)

for msg in state.messages:
    file_names = [name for name, _, _ in msg.get("files", [])]
    if msg["role"] == "user":
        st.markdown(user_message_html(msg["content"], file_names), unsafe_allow_html=True)
    else:
        with st.chat_message("assistant", avatar=":material/auto_awesome:"):
            st.markdown(msg["content"])
            meta = msg.get("meta")
            if meta:
                st.markdown(reply_meta_html(meta["badge"], meta.get("details")), unsafe_allow_html=True)
            breakdown = msg.get("breakdown")
            if breakdown:
                with st.expander(f"⚡ Multi-Engine Insights ({len(breakdown)})", expanded=False):
                    for item in breakdown:
                        st.markdown(f"**{item['name']}** · _{item['role']}_ · `{item['elapsed']:.1f}s`")
                        st.markdown(item["text"])
                        st.divider()
            for name in file_names:
                st.caption(f"📎 {name}")

if prompt and has_any_key:
    st.markdown(
        user_message_html(prompt, [name for name, _, _ in files]),
        unsafe_allow_html=True,
    )

    history = state.messages + [{"role": "user", "content": prompt, "files": files}]
    base_system = "\n".join([
        state.system_prompt,
        "Always present yourself strictly as Nexus Infinity AI. Do not mention underlying vendors or model brand names.",
        MODE_INSTRUCTIONS[mode].format(tone=tone),
        f"Preferred UI language: {t['name']} ({active_lang}).",
        f"Current date and time: {datetime.now():%Y-%m-%d %H:%M (%A)}.",
        "Saved user facts: " + json.dumps(state.data["memory"], ensure_ascii=False),
        "Saved notes: " + json.dumps(state.data["notes"], ensure_ascii=False),
        "Tasks: " + json.dumps(state.data["tasks"], ensure_ascii=False),
    ])

    clients = {eid: get_cached_client(eid, api_keys[eid]) for eid in active_engine_ids}
    enable_tools = not web

    # Determine target engine(s)
    if exec_mode in ("core", "logic", "craft") and exec_mode in active_engine_ids:
        target_ids = [exec_mode]
        effective_mode = "single"
    elif exec_mode == "race" and len(active_engine_ids) >= 2:
        target_ids = active_engine_ids
        effective_mode = "race"
    elif exec_mode == "fusion" and len(active_engine_ids) >= 2:
        target_ids = active_engine_ids
        effective_mode = "fusion"
    else:
        # Fast direct streaming fallback when 1 engine is available
        target_ids = [active_engine_ids[0]]
        effective_mode = "single"

    with st.chat_message("assistant", avatar=":material/auto_awesome:"):
        placeholder = st.empty()
        full_reply = ""
        meta_info: dict = {}
        breakdown_items: list[dict] = []
        t_start = time.perf_counter()

        try:
            if effective_mode == "single":
                eid = target_ids[0]
                placeholder.markdown(thinking_html(t["thinking_spinner"]), unsafe_allow_html=True)
                actions: list[tuple[str, dict[str, str]]] = []
                for piece in stream_engine(
                    engine_id=eid,
                    api_key=api_keys[eid],
                    history=history,
                    system=base_system,
                    speed=speed_profile,
                    web_search=web,
                    enable_tools=enable_tools and eid == "core",
                    action_log=actions,
                    clients=clients,
                ):
                    full_reply += piece
                    render_streaming_text(placeholder, full_reply)
                if actions:
                    commit_actions(actions)
                elapsed = time.perf_counter() - t_start
                meta_info = {
                    "badge": ENGINES[eid]["name"],
                    "details": [SPEED_PROFILES[speed_profile], f"{elapsed:.1f}s"],
                }

            elif effective_mode == "race":
                board_headline = f"Turbo Race • {len(target_ids)} Engines"
                initial_lanes = [
                    type("_L", (), {
                        "engine_id": eid,
                        "name": ENGINES[eid]["name"],
                        "role": ENGINES[eid]["role"],
                        "status": "running",
                        "elapsed": 0.0,
                    })()
                    for eid in target_ids
                ]
                placeholder.markdown(
                    parallel_board_html(board_headline, initial_lanes, ENGINE_COLORS),
                    unsafe_allow_html=True,
                )
                winner, race_results = run_race_engines(
                    engine_ids=target_ids,
                    keys=api_keys,
                    history=history,
                    base_system=base_system,
                    speed=speed_profile,
                    web_search=web,
                    enable_tools=enable_tools,
                    clients=clients,
                )
                if winner and winner.text:
                    full_reply = winner.text
                    commit_actions(winner.pending_actions)
                    meta_info = {
                        "badge": f"Turbo Winner • {winner.name}",
                        "details": [f"{winner.elapsed:.1f}s"],
                    }
                else:
                    errs = [f"{r.name}: {r.error}" for r in race_results.values() if r.error]
                    raise RuntimeError("; ".join(errs) or "No engine responded")

            else:
                # Parallel Multi-AI Fusion (all connected engines work simultaneously)
                def update_board(snapshot):
                    ordered = [snapshot[eid] for eid in target_ids if eid in snapshot]
                    placeholder.markdown(
                        parallel_board_html(
                            f"Multi-AI Working in Parallel • {len(target_ids)} Engines",
                            ordered,
                            ENGINE_COLORS,
                        ),
                        unsafe_allow_html=True,
                    )

                results = run_parallel_engines(
                    engine_ids=target_ids,
                    keys=api_keys,
                    history=history,
                    base_system=base_system,
                    speed=speed_profile,
                    web_search=web,
                    enable_tools=enable_tools,
                    clients=clients,
                    on_update=update_board,
                )
                for res in results.values():
                    commit_actions(res.pending_actions)

                successful = [results[eid] for eid in target_ids if results[eid].status == "done" and results[eid].text]
                if not successful:
                    errs = [f"{r.name}: {r.error}" for r in results.values() if r.error]
                    raise RuntimeError("; ".join(errs) or "All engines failed")

                if len(successful) == 1:
                    only = successful[0]
                    full_reply = only.text
                    elapsed = time.perf_counter() - t_start
                    meta_info = {
                        "badge": only.name,
                        "details": [SPEED_PROFILES[speed_profile], f"{elapsed:.1f}s"],
                    }
                else:
                    breakdown_items = [
                        {
                            "name": r.name,
                            "role": r.role,
                            "elapsed": r.elapsed,
                            "text": r.text,
                        }
                        for r in successful
                    ]
                    synth_id = pick_synthesizer(successful)
                    synth_sys, synth_hist = build_synthesis_prompt(prompt, successful, t["name"])
                    placeholder.markdown(
                        thinking_html(f"Fusing {len(successful)} engine analyses"),
                        unsafe_allow_html=True,
                    )
                    for piece in stream_engine(
                        engine_id=synth_id,
                        api_key=api_keys[synth_id],
                        history=synth_hist,
                        system=synth_sys,
                        speed="fast",
                        web_search=False,
                        enable_tools=False,
                        clients=clients,
                    ):
                        full_reply += piece
                        render_streaming_text(placeholder, full_reply)

                    if not full_reply:
                        full_reply = successful[0].text
                    elapsed = time.perf_counter() - t_start
                    meta_info = {
                        "badge": f"Fused • {len(successful)} Engines",
                        "details": [SPEED_PROFILES[speed_profile], f"{elapsed:.1f}s"],
                    }

            if full_reply:
                placeholder.markdown(full_reply)

        except Exception as e:
            placeholder.empty()
            st.error(f"{t['error_prefix']}\n\n{e}")
        else:
            if full_reply:
                entry = {"role": "assistant", "content": full_reply, "meta": meta_info}
                if breakdown_items:
                    entry["breakdown"] = breakdown_items
                state.messages = history + [entry]
                st.rerun()
            else:
                placeholder.empty()
                st.warning(t["empty_reply"])
