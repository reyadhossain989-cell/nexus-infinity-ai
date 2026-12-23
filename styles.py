"""Premium Gemini-inspired CSS styles and animated HTML components for Nexus Infinity AI."""

from __future__ import annotations

import html

GEMINI_STAR_SVG = """
<svg viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg" class="nx-star-svg" aria-hidden="true">
  <defs>
    <linearGradient id="nxStarGrad" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#a78bfa"/>
      <stop offset="48%" stop-color="#60a5fa"/>
      <stop offset="100%" stop-color="#22d3ee"/>
    </linearGradient>
  </defs>
  <path d="M32 3C34.2 19.5 44.5 29.8 61 32C44.5 34.2 34.2 44.5 32 61C29.8 44.5 19.5 34.2 3 32C19.5 29.8 29.8 19.5 32 3Z" fill="url(#nxStarGrad)"/>
</svg>
""".strip()

INLINE_STAR_SVG = """
<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" width="18" height="18" aria-hidden="true">
  <defs>
    <linearGradient id="nxMiniGrad" x1="0" y1="0" x2="24" y2="24" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#a78bfa"/>
      <stop offset="50%" stop-color="#60a5fa"/>
      <stop offset="100%" stop-color="#22d3ee"/>
    </linearGradient>
  </defs>
  <path d="M12 1.5C13 7.8 16.2 11 22.5 12C16.2 13 13 16.2 12 22.5C11 16.2 7.8 13 1.5 12C7.8 11 11 7.8 12 1.5Z" fill="url(#nxMiniGrad)"/>
</svg>
""".strip()

PREMIUM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600;700&family=Noto+Sans+Arabic:wght@400;500;600&family=Noto+Sans+Devanagari:wght@400;500;600&family=Noto+Sans+JP:wght@400;500;600&family=Noto+Sans+KR:wght@400;500;600&family=Noto+Sans+SC:wght@400;500;600&family=Noto+Sans+Tamil:wght@400;500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@600;700&display=swap');

:root {
    --nx-bg: #0a0c12;
    --nx-surface: rgba(255, 255, 255, 0.04);
    --nx-surface-hover: rgba(255, 255, 255, 0.075);
    --nx-border: rgba(255, 255, 255, 0.09);
    --nx-border-glow: rgba(139, 122, 255, 0.48);
    --nx-text: #eef2ff;
    --nx-muted: rgba(226, 232, 255, 0.66);
    --nx-accent-1: #8b7aff;
    --nx-accent-2: #4f8cff;
    --nx-accent-3: #22d3ee;
}

/* Global typography */
html, body, .stApp, .stMarkdown, .stChatInput textarea, .stButton button, .stSelectbox, .stTextInput input, .stTextArea textarea {
    font-family: 'Plus Jakarta Sans', 'Hind Siliguri', 'Noto Sans Devanagari', 'Noto Sans Tamil', 'Noto Sans Arabic', 'Noto Sans SC', 'Noto Sans JP', 'Noto Sans KR', -apple-system, BlinkMacSystemFont, sans-serif;
}

/* Deep cosmic obsidian canvas with soft animated aurora glows */
.stApp {
    background: var(--nx-bg);
    color: var(--nx-text);
    overflow-x: hidden;
}

.stApp::before {
    content: "";
    position: fixed;
    inset: -25%;
    z-index: 0;
    pointer-events: none;
    background:
        radial-gradient(circle at 20% 18%, rgba(124, 92, 255, 0.16), transparent 42%),
        radial-gradient(circle at 82% 24%, rgba(34, 211, 238, 0.12), transparent 40%),
        radial-gradient(circle at 52% 88%, rgba(79, 140, 255, 0.10), transparent 45%);
    filter: blur(40px);
    animation: nxAurora 18s ease-in-out infinite alternate;
}

.stApp > * {
    position: relative;
    z-index: 1;
}

/* Clean minimal transparent header while keeping sidebar toggle accessible */
header[data-testid="stHeader"] {
    background: transparent !important;
    border-bottom: none !important;
}
#MainMenu, footer { visibility: hidden; }

.block-container {
    max-width: 780px;
    padding-top: 3.6rem;
    padding-bottom: 6.5rem;
}

/* Smooth fade behind floating chat input so aurora blends cleanly */
[data-testid="stBottom"],
[data-testid="stBottomBlockContainer"] {
    background: linear-gradient(180deg, rgba(10, 12, 18, 0) 0%, rgba(10, 12, 18, 0.86) 38%, #0a0c12 100%) !important;
}
[data-testid="stBottom"] > div {
    background: transparent !important;
}

/* Sidebar glass refinement */
section[data-testid="stSidebar"] {
    background: rgba(12, 15, 24, 0.92) !important;
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border-right: 1px solid rgba(255, 255, 255, 0.07);
}
section[data-testid="stSidebar"] .stExpander {
    background: rgba(255, 255, 255, 0.025);
    border: 1px solid var(--nx-border);
    border-radius: 14px;
    margin-bottom: 0.55rem;
    overflow: hidden;
}
section[data-testid="stSidebar"] h2 {
    font-family: 'Space Grotesk', 'Plus Jakarta Sans', 'Hind Siliguri', sans-serif !important;
    letter-spacing: -0.02em;
    font-size: 1.18rem;
}

/* Hero Section */
.nx-hero {
    text-align: center;
    padding: 0.2rem 0 0.65rem;
    animation: nxFadeDown 0.65s cubic-bezier(0.22, 1, 0.36, 1) both;
}

.nx-eyebrow {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.65rem;
    margin-bottom: 0.55rem;
}

.nx-orb-wrap {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 42px;
    height: 42px;
    margin: 0;
    border-radius: 15px;
    background: radial-gradient(circle at 30% 30%, rgba(167, 139, 250, 0.24), rgba(34, 211, 238, 0.08) 70%, transparent);
    border: 1px solid rgba(167, 139, 250, 0.34);
    box-shadow: 0 0 28px rgba(124, 92, 255, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.14);
    animation: nxFloat 4.8s ease-in-out infinite, nxOrbPulse 3.6s ease-in-out infinite;
}

.nx-star-svg {
    width: 24px;
    height: 24px;
    filter: drop-shadow(0 0 10px rgba(96, 165, 250, 0.55));
    animation: nxSpinSlow 16s linear infinite;
}

.nx-pill-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.42rem;
    padding: 0.28rem 0.78rem;
    margin: 0;
    border-radius: 999px;
    font-size: 0.72rem;
    font-weight: 500;
    letter-spacing: 0.02em;
    color: rgba(219, 234, 254, 0.92);
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.11);
    backdrop-filter: blur(10px);
}
.nx-pill-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #22d3ee;
    box-shadow: 0 0 8px #22d3ee;
    animation: nxDotPulse 2.2s ease-in-out infinite;
}

.nx-hero h1 {
    font-family: 'Space Grotesk', 'Plus Jakarta Sans', sans-serif;
    font-size: clamp(1.7rem, 5.5vw, 2.45rem);
    font-weight: 700;
    letter-spacing: -0.035em;
    line-height: 1.1;
    margin: 0 0 0.35rem;
    background: linear-gradient(95deg, #c4b5fd 0%, #60a5fa 32%, #22d3ee 65%, #a78bfa 100%);
    background-size: 220% auto;
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    animation: nxShimmer 7s linear infinite;
}

.nx-hero p {
    font-size: clamp(0.88rem, 2.4vw, 0.98rem);
    color: var(--nx-muted);
    margin: 0 auto;
    max-width: 540px;
    line-height: 1.45;
}

/* Language pill selectbox */
[data-testid="stSelectbox"] > div > div {
    background: rgba(255, 255, 255, 0.045) !important;
    border: 1px solid var(--nx-border) !important;
    border-radius: 14px !important;
    transition: border-color 0.25s ease, box-shadow 0.25s ease, background 0.25s ease;
}
[data-testid="stSelectbox"] > div > div:hover,
[data-testid="stSelectbox"] > div > div:focus-within {
    border-color: var(--nx-border-glow) !important;
    box-shadow: 0 0 0 3px rgba(139, 122, 255, 0.14);
    background: rgba(255, 255, 255, 0.065) !important;
}

/* Audio recorder glass card */
[data-testid="stAudioInput"] {
    background: linear-gradient(145deg, rgba(255, 255, 255, 0.04), rgba(124, 92, 255, 0.03));
    border: 1px solid rgba(255, 255, 255, 0.09);
    border-radius: 20px;
    padding: 0.75rem 0.9rem 0.65rem;
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    transition: border-color 0.25s ease, box-shadow 0.25s ease;
}
[data-testid="stAudioInput"]:hover,
[data-testid="stAudioInput"]:focus-within {
    border-color: rgba(139, 122, 255, 0.38);
    box-shadow: 0 8px 28px rgba(79, 107, 255, 0.12);
}

/* Glassmorphic buttons & starter prompt cards */
.stButton button, .stDownloadButton button {
    border-radius: 16px !important;
    min-height: 2.95rem !important;
    border: 1px solid var(--nx-border) !important;
    background: linear-gradient(145deg, rgba(255, 255, 255, 0.055), rgba(255, 255, 255, 0.025)) !important;
    color: var(--nx-text) !important;
    font-weight: 500 !important;
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    box-shadow: 0 2px 12px rgba(0, 0, 0, 0.22);
    transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1),
                border-color 0.22s ease,
                background 0.22s ease,
                box-shadow 0.25s ease !important;
}

.stButton button:hover:not(:disabled),
.stDownloadButton button:hover:not(:disabled) {
    transform: translateY(-2px);
    border-color: var(--nx-border-glow) !important;
    background: linear-gradient(145deg, rgba(139, 122, 255, 0.16), rgba(34, 211, 238, 0.09)) !important;
    box-shadow: 0 8px 24px rgba(124, 92, 255, 0.22) !important;
}

.stButton button:active:not(:disabled) {
    transform: translateY(0px) scale(0.985) !important;
}

.stButton button:disabled {
    opacity: 0.42 !important;
}

/* Primary gradient accent button (Send voice / key CTAs) */
.stButton button[kind="primary"] {
    background: linear-gradient(125deg, #6d5cff 0%, #4f8cff 55%, #06b6d4 100%) !important;
    background-size: 160% auto !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
    color: #ffffff !important;
    font-weight: 600 !important;
    box-shadow: 0 6px 22px rgba(99, 102, 241, 0.32) !important;
}
.stButton button[kind="primary"]:hover:not(:disabled) {
    background-position: right center !important;
    box-shadow: 0 10px 28px rgba(56, 189, 248, 0.34) !important;
}

/* Staggered fade-up animation for starter prompt row */
[data-testid="stHorizontalBlock"] [data-testid="stColumn"] {
    animation: nxFadeUp 0.55s cubic-bezier(0.22, 1, 0.36, 1) both;
}
[data-testid="stHorizontalBlock"] [data-testid="stColumn"]:nth-child(2) {
    animation-delay: 0.08s;
}
[data-testid="stHorizontalBlock"] [data-testid="stColumn"]:nth-child(3) {
    animation-delay: 0.16s;
}

/* User message right-aligned Gemini bubble */
.nx-user-row {
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    margin: 0.85rem 0 0.5rem;
    animation: nxSendSlide 0.42s cubic-bezier(0.22, 1, 0.36, 1) both;
}

.nx-user-bubble {
    max-width: min(86%, 560px);
    padding: 0.82rem 1.12rem;
    border-radius: 22px 22px 6px 22px;
    background: linear-gradient(135deg, rgba(124, 92, 255, 0.26) 0%, rgba(79, 140, 255, 0.19) 60%, rgba(34, 211, 238, 0.14) 100%);
    border: 1px solid rgba(167, 139, 250, 0.34);
    color: #f4f7ff;
    font-size: 0.97rem;
    line-height: 1.56;
    word-wrap: break-word;
    box-shadow: 0 8px 26px rgba(79, 107, 255, 0.14), inset 0 1px 0 rgba(255, 255, 255, 0.12);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
}

.nx-files-row {
    display: flex;
    flex-wrap: wrap;
    justify-content: flex-end;
    gap: 0.35rem;
    margin-top: 0.38rem;
}
.nx-file-chip {
    font-size: 0.74rem;
    padding: 0.2rem 0.62rem;
    border-radius: 999px;
    color: rgba(219, 234, 254, 0.88);
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.11);
}

/* Assistant message card (Gemini editorial glass style) */
[data-testid="stChatMessage"] {
    background: linear-gradient(160deg, rgba(255, 255, 255, 0.038), rgba(255, 255, 255, 0.014)) !important;
    border: 1px solid rgba(255, 255, 255, 0.075) !important;
    border-radius: 22px !important;
    padding: 1.05rem 1.2rem !important;
    margin: 0.35rem 0 0.95rem !important;
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    box-shadow: 0 6px 26px rgba(0, 0, 0, 0.24);
    animation: nxReplySlide 0.48s cubic-bezier(0.22, 1, 0.36, 1) both;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li {
    line-height: 1.68;
    font-size: 0.96rem;
    color: #ecf0ff;
}

[data-testid="stChatMessage"] code {
    background: rgba(139, 122, 255, 0.14);
    border: 1px solid rgba(139, 122, 255, 0.24);
    border-radius: 7px;
    padding: 0.1rem 0.36rem;
    font-size: 0.88em;
}

[data-testid="stChatMessage"] pre {
    background: rgba(8, 10, 18, 0.85) !important;
    border: 1px solid rgba(255, 255, 255, 0.09) !important;
    border-radius: 14px !important;
}

/* Custom Gemini-style animated thinking loader */
.nx-thinking {
    display: flex;
    flex-direction: column;
    gap: 0.65rem;
    padding: 0.2rem 0;
}

.nx-thinking-head {
    display: inline-flex;
    align-items: center;
    gap: 0.55rem;
    font-size: 0.92rem;
    font-weight: 500;
    color: rgba(219, 234, 254, 0.92);
}

.nx-thinking-star {
    display: inline-flex;
    animation: nxThinkingSpin 1.8s cubic-bezier(0.4, 0, 0.2, 1) infinite;
    filter: drop-shadow(0 0 8px rgba(96, 165, 250, 0.7));
}

.nx-thinking-text {
    background: linear-gradient(90deg, #94a3b8 0%, #e0e7ff 45%, #22d3ee 60%, #94a3b8 100%);
    background-size: 220% auto;
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    animation: nxShimmer 2.2s linear infinite;
}

.nx-wave {
    display: inline-flex;
    align-items: center;
    gap: 3px;
}
.nx-wave span {
    width: 4px;
    height: 4px;
    border-radius: 50%;
    background: linear-gradient(135deg, #a78bfa, #22d3ee);
    animation: nxWaveDot 1.3s ease-in-out infinite;
}
.nx-wave span:nth-child(2) { animation-delay: 0.16s; }
.nx-wave span:nth-child(3) { animation-delay: 0.32s; }

.nx-skeleton {
    height: 11px;
    border-radius: 999px;
    background: linear-gradient(90deg,
        rgba(139, 122, 255, 0.14) 0%,
        rgba(96, 165, 250, 0.34) 38%,
        rgba(34, 211, 238, 0.28) 56%,
        rgba(139, 122, 255, 0.14) 100%);
    background-size: 240% 100%;
    animation: nxSkeletonShimmer 1.65s ease-in-out infinite;
}
.nx-sk-1 { width: 92%; }
.nx-sk-2 { width: 68%; animation-delay: 0.18s; }

/* Live streaming cursor */
.nx-cursor {
    display: inline-block;
    width: 8px;
    height: 1.05em;
    margin-left: 3px;
    vertical-align: -0.18em;
    border-radius: 3px;
    background: linear-gradient(180deg, #a78bfa, #22d3ee);
    box-shadow: 0 0 12px rgba(34, 211, 238, 0.75);
    animation: nxCursorBlink 0.85s ease-in-out infinite;
}

/* Info / Alert glass style */
[data-testid="stAlert"] {
    border-radius: 16px !important;
    border: 1px solid rgba(96, 165, 250, 0.26) !important;
    background: linear-gradient(135deg, rgba(59, 130, 246, 0.10), rgba(124, 92, 255, 0.08)) !important;
    backdrop-filter: blur(12px);
}

/* Floating glass chat input bar */
[data-testid="stChatInput"] {
    background: rgba(16, 20, 34, 0.86) !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    border-radius: 26px !important;
    backdrop-filter: blur(22px) !important;
    -webkit-backdrop-filter: blur(22px) !important;
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.42), inset 0 1px 0 rgba(255, 255, 255, 0.06) !important;
    transition: border-color 0.25s ease, box-shadow 0.25s ease !important;
}
[data-testid="stChatInput"]:focus-within {
    border-color: rgba(139, 122, 255, 0.62) !important;
    box-shadow: 0 0 0 3px rgba(139, 122, 255, 0.16), 0 14px 42px rgba(79, 107, 255, 0.25) !important;
}
[data-testid="stChatInputSubmitButton"] button {
    border-radius: 999px !important;
    background: linear-gradient(135deg, #7c5cff, #22d3ee) !important;
    color: #fff !important;
    transition: transform 0.2s ease, filter 0.2s ease !important;
}
[data-testid="stChatInputSubmitButton"] button:hover:not(:disabled) {
    transform: scale(1.06);
    filter: brightness(1.08);
}

/* Keyframes */
@keyframes nxAurora {
    0% { transform: translate(0, 0) scale(1); }
    100% { transform: translate(3%, -2%) scale(1.06); }
}
@keyframes nxFadeDown {
    from { opacity: 0; transform: translateY(-10px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes nxFadeUp {
    from { opacity: 0; transform: translateY(14px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes nxSendSlide {
    from { opacity: 0; transform: translateY(16px) translateX(8px) scale(0.96); }
    to { opacity: 1; transform: translateY(0) translateX(0) scale(1); }
}
@keyframes nxReplySlide {
    from { opacity: 0; transform: translateY(14px) scale(0.985); }
    to { opacity: 1; transform: translateY(0) scale(1); }
}
@keyframes nxFloat {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-5px); }
}
@keyframes nxOrbPulse {
    0%, 100% { box-shadow: 0 0 28px rgba(124, 92, 255, 0.26), inset 0 1px 0 rgba(255, 255, 255, 0.14); }
    50% { box-shadow: 0 0 46px rgba(34, 211, 238, 0.34), inset 0 1px 0 rgba(255, 255, 255, 0.22); }
}
@keyframes nxSpinSlow {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}
@keyframes nxThinkingSpin {
    0% { transform: rotate(0deg) scale(0.92); }
    50% { transform: rotate(180deg) scale(1.12); }
    100% { transform: rotate(360deg) scale(0.92); }
}
@keyframes nxShimmer {
    0% { background-position: 0% center; }
    100% { background-position: 220% center; }
}
@keyframes nxSkeletonShimmer {
    0% { background-position: 120% 0; }
    100% { background-position: -120% 0; }
}
@keyframes nxWaveDot {
    0%, 80%, 100% { transform: translateY(0); opacity: 0.45; }
    40% { transform: translateY(-4px); opacity: 1; }
}
@keyframes nxDotPulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.55; transform: scale(0.8); }
}
@keyframes nxCursorBlink {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.2; }
}

/* Mobile responsiveness */
@media (max-width: 640px) {
    .block-container {
        padding-top: 3.1rem;
        padding-left: 0.9rem;
        padding-right: 0.9rem;
        padding-bottom: 6.5rem;
    }
    .nx-orb-wrap {
        width: 52px;
        height: 52px;
        border-radius: 18px;
    }
    .nx-star-svg {
        width: 28px;
        height: 28px;
    }
    .nx-user-bubble {
        max-width: 92%;
        font-size: 0.94rem;
    }
    [data-testid="stChatMessage"] {
        padding: 0.85rem 0.95rem !important;
        border-radius: 18px !important;
    }
}

/* Respect accessibility reduced-motion preference */
@media (prefers-reduced-motion: reduce) {
    .stApp::before, .nx-hero, .nx-orb-wrap, .nx-star-svg, .nx-pill-dot,
    .nx-hero h1, .nx-user-row, [data-testid="stChatMessage"],
    .nx-thinking-star, .nx-thinking-text, .nx-wave span, .nx-skeleton, .nx-cursor,
    [data-testid="stHorizontalBlock"] [data-testid="stColumn"] {
        animation: none !important;
    }
}
</style>
""".strip()


def hero_html(subtitle: str, badge_text: str, rtl: bool = False) -> str:
    dir_attr = ' dir="rtl"' if rtl else ""
    safe_sub = html.escape(subtitle)
    safe_badge = html.escape(badge_text)
    return (
        '<div class="nx-hero">'
        f'<div class="nx-eyebrow"><span class="nx-orb-wrap">{GEMINI_STAR_SVG}</span>'
        f'<span class="nx-pill-badge"><span class="nx-pill-dot"></span>{safe_badge}</span></div>'
        '<h1>Nexus Infinity AI</h1>'
        f'<p{dir_attr}>{safe_sub}</p>'
        '</div>'
    )


def user_message_html(content: str, file_names: list[str] | None = None) -> str:
    escaped = html.escape(content).replace("\n", "<br>")
    chips = ""
    if file_names:
        items = "".join(
            f'<span class="nx-file-chip">📎 {html.escape(name)}</span>' for name in file_names
        )
        chips = f'<div class="nx-files-row">{items}</div>'
    return (
        '<div class="nx-user-row">'
        f'<div class="nx-user-bubble" dir="auto">{escaped}</div>'
        f'{chips}'
        '</div>'
    )


def thinking_html(label: str) -> str:
    safe_label = html.escape(label)
    return (
        '<div class="nx-thinking">'
        '<div class="nx-thinking-head">'
        f'<span class="nx-thinking-star">{INLINE_STAR_SVG}</span>'
        f'<span class="nx-thinking-text">{safe_label}</span>'
        '<span class="nx-wave"><span></span><span></span><span></span></span>'
        '</div>'
        '<div class="nx-skeleton nx-sk-1"></div>'
        '<div class="nx-skeleton nx-sk-2"></div>'
        '</div>'
    )
