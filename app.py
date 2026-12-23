import json
import os
from datetime import datetime
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

from i18n import LANGUAGES, TRANSLATIONS, detect_language

load_dotenv()

st.set_page_config(page_title="Nexus Infinity AI", page_icon="⚡", layout="centered")

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;700&family=Noto+Sans+Arabic:wght@400;600&family=Noto+Sans+Devanagari:wght@400;600&family=Noto+Sans+Tamil:wght@400;600&family=Unbounded:wght@600&display=swap');
.stMarkdown, .stChatInput textarea, .stButton button {
    font-family: 'Hind Siliguri', 'Noto Sans Devanagari', 'Noto Sans Tamil', 'Noto Sans Arabic', sans-serif;
}
.block-container { max-width: 820px; padding-top: 4rem; }
.hero { text-align: center; padding: 1rem 0 1rem; }
.hero h1 {
    font-family: 'Unbounded', sans-serif; font-size: clamp(1.5rem, 5vw, 2.4rem);
    background: linear-gradient(90deg, #7c5cff, #00b8d9);
    -webkit-background-clip: text; background-clip: text; color: transparent;
}
.hero p { opacity: .75; margin: 0; }
[data-testid="stChatMessage"] {
    border: 1px solid rgba(124, 92, 255, .22); border-radius: 18px; padding: 1rem;
}
.stButton button { border-radius: 14px; min-height: 3.2rem; border-color: rgba(124, 92, 255, .4); }
.stButton button:hover { border-color: #7c5cff; background: rgba(124, 92, 255, .10); }
</style>
""",
    unsafe_allow_html=True,
)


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
    "auto": "",  # Filled dynamically from the active UI language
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

MODELS = ["gemini-3.8-flash", "gemini-3.5-flash-lite"]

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


def remember(fact: str) -> str:
    """Save a lasting fact or preference, only when the user asks to remember it."""
    state.data["memory"].append(fact)
    save_data()
    return "saved"


def add_note(text: str) -> str:
    """Save a note for the user."""
    state.data["notes"].append(text)
    save_data()
    return "saved"


def add_task(title: str, due: str = "") -> str:
    """Add a to-do or reminder. due is 'YYYY-MM-DD HH:MM', or empty if no time."""
    if due:
        try:
            datetime.strptime(due, "%Y-%m-%d %H:%M")
        except ValueError:
            return "invalid due format, use YYYY-MM-DD HH:MM"
    state.data["tasks"].append({"title": title, "due": due, "done": False})
    save_data()
    return "added"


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


def to_parts(message):
    parts = [types.Part.from_text(text=message["content"])]
    for _, mime, raw in message.get("files", []):
        parts.append(types.Part.from_bytes(data=raw, mime_type=mime))
    return parts


state = st.session_state
if "data" not in state:
    state.data = load_data()
state.setdefault("voice_id", 0)
state.setdefault("voice", None)
state.setdefault("messages", [])
state.setdefault("pending", None)
state.setdefault("lang_choice", "auto")
state.setdefault("preset", "auto")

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


@st.cache_resource(max_entries=5)
def get_client(key):
    return genai.Client(api_key=key)


subtitle_dir = ' dir="rtl"' if t["rtl"] else ""
st.markdown(
    f'<div class="hero"><h1>Nexus Infinity AI</h1>'
    f"<p{subtitle_dir}>{t['subtitle']}</p></div>",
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

# Refresh active language if user changed the dropdown on this run
active_lang = detected_lang if state.lang_choice == "auto" else state.lang_choice
if active_lang not in TRANSLATIONS:
    active_lang = "en"
t = TRANSLATIONS[active_lang]
if state.preset == "auto" and state.get("last_auto_lang") != active_lang:
    state.system_prompt = t["default_system_prompt"]
    state.last_auto_lang = active_lang

with st.sidebar:
    st.header(t["settings_header"])
    typed_key = st.text_input(
        t["api_key_label"],
        type="password",
        help=t["api_key_help"],
    )
    secret_key = ""
    try:
        secret_key = st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        pass
    api_key = (
        typed_key.strip()
        or os.getenv("GEMINI_API_KEY", "").strip()
        or str(secret_key).strip()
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
    model_name = st.selectbox(t["model_label"], MODELS)
    thinking = st.select_slider(t["thinking_label"], ["low", "medium", "high"], value="medium")
    st.selectbox(
        t["persona_label"],
        list(PRESET_LABELS),
        key="preset",
        format_func=lambda k: PRESET_LABELS[k],
        on_change=apply_preset,
    )
    st.text_area(t["system_prompt_label"], key="system_prompt", height=140)
    st.button(t["clear_chat"], on_click=clear_chat, width="stretch")
    if state.messages:
        transcript = "\n\n".join(f"{m['role']}: {m['content']}" for m in state.messages)
        st.download_button(t["download_chat"], transcript, "nexus_chat.txt", width="stretch")

with st.sidebar:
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

if not api_key:
    st.info(t["api_key_missing"])

st.audio_input(t["voice_label"], key=f"mic{state.voice_id}")
st.button(t["voice_send"], on_click=send_voice, disabled=not api_key)

typed = st.chat_input(
    t["chat_placeholder"],
    disabled=not api_key,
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
        col.button(label, on_click=queue_prompt, args=(text,), width="stretch", disabled=not api_key)

AVATARS = {"user": "🧑", "assistant": "⚡"}
for msg in state.messages:
    with st.chat_message(msg["role"], avatar=AVATARS[msg["role"]]):
        st.markdown(msg["content"])
        for name, _, _ in msg.get("files", []):
            st.caption(f"📎 {name}")

if prompt and api_key:
    with st.chat_message("user", avatar=AVATARS["user"]):
        st.markdown(prompt)

    history = state.messages + [{"role": "user", "content": prompt, "files": files}]
    contents = [
        types.Content(role="user" if m["role"] == "user" else "model", parts=to_parts(m))
        for m in history[-31:]
    ]
    system = "\n".join([
        state.system_prompt,
        MODE_INSTRUCTIONS[mode].format(tone=tone),
        f"Preferred UI language: {t['name']} ({active_lang}).",
        f"Current date and time: {datetime.now():%Y-%m-%d %H:%M (%A)}.",
        "Saved user facts: " + json.dumps(state.data["memory"], ensure_ascii=False),
        "Saved notes: " + json.dumps(state.data["notes"], ensure_ascii=False),
        "Tasks: " + json.dumps(state.data["tasks"], ensure_ascii=False),
    ])
    tools = [types.Tool(google_search=types.GoogleSearch())] if web else [remember, add_note, add_task]
    config = types.GenerateContentConfig(
        system_instruction=system,
        thinking_config=types.ThinkingConfig(thinking_level=thinking),
        tools=tools,
    )

    with st.chat_message("assistant", avatar=AVATARS["assistant"]):
        try:
            with st.spinner(t["thinking_spinner"]):
                reply = get_client(api_key).models.generate_content(
                    model=model_name, contents=contents, config=config
                ).text
        except Exception as e:
            st.error(f"{t['error_prefix']}\n\n{e}")
        else:
            if reply:
                state.messages = history + [{"role": "assistant", "content": reply}]
                st.rerun()
            else:
                st.warning(t["empty_reply"])
