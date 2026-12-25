"""Exclusive obsidian-glass UI styles and live Multi-AI animated components for Nexus Infinity AI."""

from __future__ import annotations

import html
from typing import Any

NEXUS_EMBLEM_SVG = """
<svg viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg" class="nx-star-svg" aria-hidden="true">
  <defs>
    <linearGradient id="nxStarGrad" x1="6" y1="6" x2="58" y2="58" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#c4b5fd"/>
      <stop offset="45%" stop-color="#60a5fa"/>
      <stop offset="100%" stop-color="#22d3ee"/>
    </linearGradient>
  </defs>
  <path d="M32 4C34.4 20 44 29.6 60 32C44 34.4 34.4 44 32 60C29.6 44 20 34.4 4 32C20 29.6 29.6 20 32 4Z" fill="url(#nxStarGrad)"/>
  <circle cx="32" cy="32" r="4.5" fill="#ffffff" fill-opacity="0.92"/>
</svg>
""".strip()

INLINE_STAR_SVG = """
<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" width="17" height="17" aria-hidden="true">
  <defs>
    <linearGradient id="nxMiniGrad" x1="0" y1="0" x2="24" y2="24" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#c4b5fd"/>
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
    --nx-bg: #06070d;
    --nx-surface: rgba(255, 255, 255, 0.036);
    --nx-surface-strong: rgba(255, 255, 255, 0.06);
    --nx-border: rgba(255, 255, 255, 0.085);
    --nx-border-glow: rgba(129, 140, 248, 0.55);
    --nx-text: #f1f5ff;
    --nx-muted: rgba(214, 224, 255, 0.64);
    --nx-cyan: #22d3ee;
    --nx-indigo: #818cf8;
    --nx-violet: #c084fc;
    --nx-emerald: #34d399;
}

/* Global typography across all 20 languages */
html, body, .stApp, .stMarkdown, .stChatInput textarea, .stButton button, .stSelectbox, .stTextInput input, .stTextArea textarea, .stRadio label {
    font-family: 'Plus Jakarta Sans', 'Hind Siliguri', 'Noto Sans Devanagari', 'Noto Sans Tamil', 'Noto Sans Arabic', 'Noto Sans SC', 'Noto Sans JP', 'Noto Sans KR', -apple-system, BlinkMacSystemFont, sans-serif;
}

/* Deep obsidian velvet canvas */
.stApp {
    background: var(--nx-bg);
    color: var(--nx-text);
    overflow-x: hidden;
}

/* Subtle architectural grid + breathing aurora mesh */
.stApp::before {
    content: "";
    position: fixed;
    inset: -25%;
    z-index: 0;
    pointer-events: none;
    background:
        radial-gradient(ellipse 46% 36% at 18% 14%, rgba(99, 102, 241, 0.22), transparent 62%),
        radial-gradient(ellipse 44% 34% at 84% 20%, rgba(34, 211, 238, 0.16), transparent 60%),
        radial-gradient(ellipse 40% 34% at 50% 90%, rgba(192, 132, 252, 0.13), transparent 64%);
    filter: blur(46px);
    animation: nxAurora 20s ease-in-out infinite alternate;
}

.stApp::after {
    content: "";
    position: fixed;
    inset: 0;
    z-index: 0;
    pointer-events: none;
    background-image: radial-gradient(rgba(255, 255, 255, 0.045) 1px, transparent 1px);
    background-size: 28px 28px;
    mask-image: radial-gradient(ellipse 80% 60% at 50% 18%, #000 0%, transparent 78%);
    -webkit-mask-image: radial-gradient(ellipse 80% 60% at 50% 18%, #000 0%, transparent 78%);
}

.stApp > * {
    position: relative;
    z-index: 1;
}

/* Fully transparent minimal header (keeps sidebar toggle reachable on mobile) */
header[data-testid="stHeader"] {
    background: transparent !important;
    border-bottom: none !important;
}
#MainMenu, footer { visibility: hidden; }

.block-container {
    max-width: 800px;
    padding-top: 3.1rem;
    padding-bottom: 6.8rem;
}

/* Seamless fade under floating chat composer */
[data-testid="stBottom"],
[data-testid="stBottomBlockContainer"] {
    background: linear-gradient(180deg, rgba(6, 7, 13, 0) 0%, rgba(6, 7, 13, 0.88) 40%, #06070d 100%) !important;
}
[data-testid="stBottom"] > div {
    background: transparent !important;
}

/* Luxury frosted sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, rgba(10, 12, 22, 0.96) 0%, rgba(8, 9, 17, 0.98) 100%) !important;
    backdrop-filter: blur(24px);
    -webkit-backdrop-filter: blur(24px);
    border-right: 1px solid rgba(255, 255, 255, 0.07);
}
section[data-testid="stSidebar"] .stExpander {
    background: rgba(255, 255, 255, 0.024);
    border: 1px solid var(--nx-border);
    border-radius: 14px;
    margin-bottom: 0.5rem;
    overflow: hidden;
    transition: border-color 0.22s ease;
}
section[data-testid="stSidebar"] .stExpander:hover {
    border-color: rgba(129, 140, 248, 0.35);
}
section[data-testid="stSidebar"] h2 {
    font-family: 'Space Grotesk', 'Plus Jakarta Sans', 'Hind Siliguri', sans-serif !important;
    letter-spacing: -0.02em;
    font-size: 1.12rem;
}

/* Exclusive Hero */
.nx-hero {
    text-align: center;
    padding: 0.1rem 0 0.55rem;
    animation: nxFadeDown 0.65s cubic-bezier(0.22, 1, 0.36, 1) both;
}

.nx-eyebrow {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.7rem;
    margin-bottom: 0.5rem;
    flex-wrap: wrap;
}

/* Iridescent spinning conic border orb */
.nx-orb-ring {
    position: relative;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 46px;
    height: 46px;
    border-radius: 16px;
    padding: 1.5px;
    background: conic-gradient(from 0deg, #818cf8, #22d3ee, #c084fc, #818cf8);
    box-shadow: 0 0 32px rgba(99, 102, 241, 0.34);
    animation: nxFloat 4.6s ease-in-out infinite, nxRingGlow 3.6s ease-in-out infinite;
}

.nx-orb-inner {
    width: 100%;
    height: 100%;
    border-radius: 14.5px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: radial-gradient(circle at 30% 25%, #191d33, #090b14 78%);
}

.nx-star-svg {
    width: 24px;
    height: 24px;
    filter: drop-shadow(0 0 10px rgba(34, 211, 238, 0.55));
    animation: nxSpinSlow 18s linear infinite;
}

.nx-pill-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.44rem;
    padding: 0.32rem 0.85rem;
    border-radius: 999px;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: rgba(226, 236, 255, 0.94);
    background: linear-gradient(135deg, rgba(129, 140, 248, 0.14), rgba(34, 211, 238, 0.08));
    border: 1px solid rgba(165, 180, 252, 0.24);
    backdrop-filter: blur(12px);
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.10);
}

.nx-pill-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--nx-emerald);
    box-shadow: 0 0 10px var(--nx-emerald);
    animation: nxDotPulse 2.2s ease-in-out infinite;
}

.nx-hero h1 {
    font-family: 'Space Grotesk', 'Plus Jakarta Sans', sans-serif;
    font-size: clamp(1.75rem, 5.8vw, 2.55rem);
    font-weight: 700;
    letter-spacing: -0.04em;
    line-height: 1.08;
    margin: 0 0 0.32rem;
    background: linear-gradient(96deg, #ffffff 0%, #c4b5fd 28%, #60a5fa 56%, #22d3ee 80%, #ffffff 100%);
    background-size: 240% auto;
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    animation: nxShimmer 7.5s linear infinite;
}

.nx-hero p {
    font-size: clamp(0.88rem, 2.4vw, 0.97rem);
    color: var(--nx-muted);
    margin: 0 auto 0.52rem;
    max-width: 560px;
    line-height: 1.45;
}

/* Engine status micro-pills (white-labeled: Core, Logic, Craft) */
.nx-engine-strip {
    display: inline-flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 0.42rem;
    margin-top: 0.1rem;
}

.nx-eng-chip {
    display: inline-flex;
    align-items: center;
    gap: 0.34rem;
    padding: 0.18rem 0.62rem;
    border-radius: 999px;
    font-size: 0.7rem;
    font-weight: 500;
    letter-spacing: 0.015em;
    color: rgba(226, 232, 255, 0.86);
    background: rgba(255, 255, 255, 0.036);
    border: 1px solid rgba(255, 255, 255, 0.085);
}

.nx-eng-chip.offline {
    opacity: 0.62;
}

.nx-eng-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
}

/* Selectbox glass pills */
[data-testid="stSelectbox"] > div > div {
    background: rgba(255, 255, 255, 0.04) !important;
    border: 1px solid var(--nx-border) !important;
    border-radius: 14px !important;
    transition: border-color 0.24s ease, box-shadow 0.24s ease, background 0.24s ease;
}
[data-testid="stSelectbox"] > div > div:hover,
[data-testid="stSelectbox"] > div > div:focus-within {
    border-color: var(--nx-border-glow) !important;
    box-shadow: 0 0 0 3px rgba(129, 140, 248, 0.15);
    background: rgba(255, 255, 255, 0.065) !important;
}

/* Audio studio glass container */
[data-testid="stAudioInput"] {
    background: linear-gradient(145deg, rgba(255, 255, 255, 0.042), rgba(99, 102, 241, 0.04));
    border: 1px solid rgba(255, 255, 255, 0.095);
    border-radius: 20px;
    padding: 0.72rem 0.9rem 0.6rem;
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.05);
    transition: border-color 0.24s ease, box-shadow 0.24s ease;
}
[data-testid="stAudioInput"]:hover,
[data-testid="stAudioInput"]:focus-within {
    border-color: rgba(129, 140, 248, 0.45);
    box-shadow: 0 10px 30px rgba(79, 107, 255, 0.16);
}

/* Glassmorphic starter & secondary buttons */
.stButton button, .stDownloadButton button {
    border-radius: 16px !important;
    min-height: 2.95rem !important;
    border: 1px solid var(--nx-border) !important;
    background: linear-gradient(155deg, rgba(255, 255, 255, 0.055), rgba(255, 255, 255, 0.018)) !important;
    color: var(--nx-text) !important;
    font-weight: 500 !important;
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.06);
    transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1),
                border-color 0.24s ease,
                background 0.24s ease,
                box-shadow 0.26s ease !important;
}
.stButton button:hover:not(:disabled),
.stDownloadButton button:hover:not(:disabled) {
    transform: translateY(-2.5px);
    border-color: rgba(129, 140, 248, 0.62) !important;
    background: linear-gradient(135deg, rgba(129, 140, 248, 0.18), rgba(34, 211, 238, 0.10)) !important;
    box-shadow: 0 12px 28px rgba(99, 102, 241, 0.24) !important;
}
.stButton button:active:not(:disabled) {
    transform: translateY(0) scale(0.985) !important;
}
.stButton button:disabled {
    opacity: 0.42 !important;
}

/* Primary iridescent action button */
.stButton button[kind="primary"] {
    background: linear-gradient(125deg, #6366f1 0%, #3b82f6 50%, #06b6d4 100%) !important;
    background-size: 180% auto !important;
    border: 1px solid rgba(255, 255, 255, 0.22) !important;
    color: #ffffff !important;
    font-weight: 600 !important;
    box-shadow: 0 8px 24px rgba(59, 130, 246, 0.34), inset 0 1px 0 rgba(255, 255, 255, 0.22) !important;
}
.stButton button[kind="primary"]:hover:not(:disabled) {
    background-position: right center !important;
    box-shadow: 0 12px 32px rgba(34, 211, 238, 0.36) !important;
}

/* Staggered starter entrance */
[data-testid="stHorizontalBlock"] [data-testid="stColumn"] {
    animation: nxFadeUp 0.55s cubic-bezier(0.22, 1, 0.36, 1) both;
}
[data-testid="stHorizontalBlock"] [data-testid="stColumn"]:nth-child(2) { animation-delay: 0.07s; }
[data-testid="stHorizontalBlock"] [data-testid="stColumn"]:nth-child(3) { animation-delay: 0.14s; }

/* Right-aligned sleek user bubble */
.nx-user-row {
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    margin: 0.9rem 0 0.52rem;
    animation: nxSendSlide 0.42s cubic-bezier(0.22, 1, 0.36, 1) both;
}

.nx-user-bubble {
    max-width: min(86%, 560px);
    padding: 0.85rem 1.15rem;
    border-radius: 22px 22px 6px 22px;
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.28) 0%, rgba(59, 130, 246, 0.20) 58%, rgba(34, 211, 238, 0.16) 100%);
    border: 1px solid rgba(165, 180, 252, 0.34);
    color: #f6f8ff;
    font-size: 0.96rem;
    line-height: 1.56;
    word-wrap: break-word;
    box-shadow: 0 10px 28px rgba(59, 130, 246, 0.16), inset 0 1px 0 rgba(255, 255, 255, 0.14);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
}

.nx-files-row {
    display: flex;
    flex-wrap: wrap;
    justify-content: flex-end;
    gap: 0.36rem;
    margin-top: 0.4rem;
}
.nx-file-chip {
    font-size: 0.73rem;
    padding: 0.2rem 0.65rem;
    border-radius: 999px;
    color: rgba(224, 238, 255, 0.9);
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.12);
}

/* Assistant editorial luxury glass card */
[data-testid="stChatMessage"] {
    background: linear-gradient(160deg, rgba(255, 255, 255, 0.042), rgba(255, 255, 255, 0.012)) !important;
    border: 1px solid rgba(255, 255, 255, 0.085) !important;
    border-radius: 22px !important;
    padding: 1.05rem 1.25rem !important;
    margin: 0.3rem 0 0.75rem !important;
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    box-shadow: 0 10px 34px rgba(0, 0, 0, 0.32), inset 0 1px 0 rgba(255, 255, 255, 0.05);
    animation: nxReplySlide 0.48s cubic-bezier(0.22, 1, 0.36, 1) both;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li {
    line-height: 1.68;
    font-size: 0.96rem;
    color: #eef2ff;
}

[data-testid="stChatMessage"] code {
    background: rgba(129, 140, 248, 0.14);
    border: 1px solid rgba(129, 140, 248, 0.24);
    border-radius: 7px;
    padding: 0.1rem 0.36rem;
    font-size: 0.88em;
}

[data-testid="stChatMessage"] pre {
    background: rgba(6, 8, 15, 0.9) !important;
    border: 1px solid rgba(255, 255, 255, 0.09) !important;
    border-radius: 14px !important;
}

/* Meta badge under assistant replies */
.nx-reply-meta {
    display: inline-flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.4rem;
    margin: 0.15rem 0 0.45rem;
}
.nx-meta-pill {
    font-size: 0.69rem;
    font-weight: 500;
    padding: 0.16rem 0.58rem;
    border-radius: 999px;
    color: rgba(199, 214, 255, 0.84);
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.09);
}

/* Live 3-Lane Multi-AI Parallel Progress Board */
.nx-board {
    display: flex;
    flex-direction: column;
    gap: 0.55rem;
    padding: 0.2rem 0;
}
.nx-board-head {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    font-size: 0.88rem;
    font-weight: 600;
    color: rgba(226, 236, 255, 0.95);
    margin-bottom: 0.1rem;
}
.nx-thinking-star {
    display: inline-flex;
    animation: nxThinkingSpin 1.7s cubic-bezier(0.4, 0, 0.2, 1) infinite;
    filter: drop-shadow(0 0 8px rgba(34, 211, 238, 0.7));
}
.nx-thinking-text {
    background: linear-gradient(90deg, #a5b4fc 0%, #f8fafc 45%, #22d3ee 70%, #a5b4fc 100%);
    background-size: 220% auto;
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    animation: nxShimmer 2.1s linear infinite;
}

.nx-lane {
    display: flex;
    flex-direction: column;
    gap: 0.3rem;
    padding: 0.52rem 0.72rem;
    border-radius: 13px;
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.075);
}
.nx-lane.done {
    border-color: rgba(52, 211, 153, 0.32);
    background: rgba(52, 211, 153, 0.05);
}
.nx-lane.error {
    border-color: rgba(248, 113, 113, 0.32);
    background: rgba(248, 113, 113, 0.05);
}
.nx-lane-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    font-size: 0.79rem;
}
.nx-lane-title {
    display: inline-flex;
    align-items: center;
    gap: 0.42rem;
    font-weight: 600;
    color: #eef2ff;
}
.nx-lane-role {
    font-weight: 400;
    color: var(--nx-muted);
    font-size: 0.72rem;
}
.nx-lane-status {
    font-size: 0.72rem;
    font-weight: 600;
    color: #93c5fd;
    white-space: nowrap;
}
.nx-lane.done .nx-lane-status { color: var(--nx-emerald); }
.nx-lane.error .nx-lane-status { color: #fca5a5; }
.nx-lane.skipped .nx-lane-status { color: var(--nx-muted); }

.nx-lane-bar {
    height: 4px;
    border-radius: 999px;
    overflow: hidden;
    background: rgba(255, 255, 255, 0.07);
}
.nx-lane-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, rgba(129, 140, 248, 0.25), #22d3ee, rgba(192, 132, 252, 0.4));
    background-size: 200% 100%;
    animation: nxSkeletonShimmer 1.3s ease-in-out infinite;
}
.nx-lane.done .nx-lane-fill {
    width: 100% !important;
    background: linear-gradient(90deg, #34d399, #22d3ee);
    animation: none;
}
.nx-lane.error .nx-lane-fill {
    width: 100% !important;
    background: rgba(248, 113, 113, 0.65);
    animation: none;
}
.nx-lane.skipped .nx-lane-fill {
    width: 100% !important;
    background: rgba(255, 255, 255, 0.14);
    animation: none;
}

/* Simple thinking wave (single-engine mode) */
.nx-wave { display: inline-flex; align-items: center; gap: 3px; }
.nx-wave span {
    width: 4px; height: 4px; border-radius: 50%;
    background: linear-gradient(135deg, #c084fc, #22d3ee);
    animation: nxWaveDot 1.3s ease-in-out infinite;
}
.nx-wave span:nth-child(2) { animation-delay: 0.16s; }
.nx-wave span:nth-child(3) { animation-delay: 0.32s; }

.nx-skeleton {
    height: 10px;
    border-radius: 999px;
    background: linear-gradient(90deg,
        rgba(129, 140, 248, 0.14) 0%,
        rgba(96, 165, 250, 0.38) 40%,
        rgba(34, 211, 238, 0.32) 58%,
        rgba(129, 140, 248, 0.14) 100%);
    background-size: 240% 100%;
    animation: nxSkeletonShimmer 1.5s ease-in-out infinite;
}
.nx-sk-1 { width: 92%; }
.nx-sk-2 { width: 66%; animation-delay: 0.16s; }

/* Live streaming cursor */
.nx-cursor {
    display: inline-block;
    width: 8px;
    height: 1.05em;
    margin-left: 3px;
    vertical-align: -0.18em;
    border-radius: 3px;
    background: linear-gradient(180deg, #c084fc, #22d3ee);
    box-shadow: 0 0 12px rgba(34, 211, 238, 0.85);
    animation: nxCursorBlink 0.8s ease-in-out infinite;
}

/* Floating glass composer */
[data-testid="stChatInput"] {
    background: rgba(14, 17, 30, 0.88) !important;
    border: 1px solid rgba(255, 255, 255, 0.13) !important;
    border-radius: 28px !important;
    backdrop-filter: blur(24px) !important;
    -webkit-backdrop-filter: blur(24px) !important;
    box-shadow: 0 14px 44px rgba(0, 0, 0, 0.50), inset 0 1px 0 rgba(255, 255, 255, 0.08) !important;
    transition: border-color 0.25s ease, box-shadow 0.25s ease !important;
}
[data-testid="stChatInput"]:focus-within {
    border-color: rgba(129, 140, 248, 0.72) !important;
    box-shadow: 0 0 0 3px rgba(129, 140, 248, 0.18), 0 16px 46px rgba(59, 130, 246, 0.28) !important;
}
[data-testid="stChatInputSubmitButton"] button {
    border-radius: 999px !important;
    background: linear-gradient(135deg, #6366f1, #22d3ee) !important;
    color: #fff !important;
    transition: transform 0.2s ease, filter 0.2s ease !important;
}
[data-testid="stChatInputSubmitButton"] button:hover:not(:disabled) {
    transform: scale(1.06);
    filter: brightness(1.1);
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 16px !important;
    border: 1px solid rgba(129, 140, 248, 0.28) !important;
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.10), rgba(34, 211, 238, 0.07)) !important;
    backdrop-filter: blur(12px);
}

/* Keyframes */
@keyframes nxAurora {
    0% { transform: translate(0, 0) scale(1); }
    100% { transform: translate(3.5%, -2.5%) scale(1.07); }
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
    50% { transform: translateY(-4px); }
}
@keyframes nxRingGlow {
    0%, 100% { box-shadow: 0 0 26px rgba(99, 102, 241, 0.30); }
    50% { box-shadow: 0 0 42px rgba(34, 211, 238, 0.38); }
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
    100% { background-position: 240% center; }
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
    50% { opacity: 0.52; transform: scale(0.78); }
}
@keyframes nxCursorBlink {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.2; }
}

@media (max-width: 640px) {
    .block-container {
        padding-top: 2.9rem;
        padding-left: 0.85rem;
        padding-right: 0.85rem;
        padding-bottom: 6.4rem;
    }
    .nx-orb-ring { width: 42px; height: 42px; border-radius: 14px; }
    .nx-orb-inner { border-radius: 12.5px; }
    .nx-user-bubble { max-width: 92%; font-size: 0.94rem; }
    [data-testid="stChatMessage"] { padding: 0.88rem 0.98rem !important; border-radius: 18px !important; }
    .nx-lane-role { display: none; }
}

@media (prefers-reduced-motion: reduce) {
    .stApp::before, .nx-hero, .nx-orb-ring, .nx-star-svg, .nx-pill-dot,
    .nx-hero h1, .nx-user-row, [data-testid="stChatMessage"],
    .nx-thinking-star, .nx-thinking-text, .nx-wave span, .nx-skeleton, .nx-lane-fill,
    .nx-cursor, [data-testid="stHorizontalBlock"] [data-testid="stColumn"] {
        animation: none !important;
    }
}
</style>
""".strip()


def hero_html(
    subtitle: str,
    badge_text: str,
    engines_status: list[tuple[str, str, bool]] | None = None,
    rtl: bool = False,
) -> str:
    dir_attr = ' dir="rtl"' if rtl else ""
    safe_sub = html.escape(subtitle)
    safe_badge = html.escape(badge_text)
    strip = ""
    if engines_status:
        chips = []
        for label, color, active in engines_status:
            cls = "nx-eng-chip" if active else "nx-eng-chip offline"
            dot_color = color if active else "rgba(148,163,184,0.6)"
            chips.append(
                f'<span class="{cls}"><span class="nx-eng-dot" style="background:{dot_color};'
                f'box-shadow:0 0 8px {dot_color};"></span>{html.escape(label)}</span>'
            )
        strip = f'<div class="nx-engine-strip">{"".join(chips)}</div>'

    return (
        '<div class="nx-hero">'
        '<div class="nx-eyebrow">'
        f'<span class="nx-orb-ring"><span class="nx-orb-inner">{NEXUS_EMBLEM_SVG}</span></span>'
        f'<span class="nx-pill-badge"><span class="nx-pill-dot"></span>{safe_badge}</span>'
        '</div>'
        '<h1>Nexus Infinity AI</h1>'
        f'<p{dir_attr}>{safe_sub}</p>'
        f'{strip}'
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
        '<div class="nx-board">'
        '<div class="nx-board-head">'
        f'<span class="nx-thinking-star">{INLINE_STAR_SVG}</span>'
        f'<span class="nx-thinking-text">{safe_label}</span>'
        '<span class="nx-wave"><span></span><span></span><span></span></span>'
        '</div>'
        '<div class="nx-skeleton nx-sk-1"></div>'
        '<div class="nx-skeleton nx-sk-2"></div>'
        '</div>'
    )


def parallel_board_html(
    headline: str,
    lanes: list[Any],
    engine_colors: dict[str, str],
) -> str:
    safe_head = html.escape(headline)
    rows = []
    for res in lanes:
        color = engine_colors.get(res.engine_id, "#818cf8")
        st_cls = res.status if res.status in ("done", "error", "skipped") else "running"
        if res.status == "done":
            right = f"✓ {res.elapsed:.1f}s"
        elif res.status == "skipped":
            right = "Skipped"
        elif res.status == "error":
            right = "Fallback"
        else:
            right = "Working…"
        rows.append(
            f'<div class="nx-lane {st_cls}">'
            '<div class="nx-lane-top">'
            f'<span class="nx-lane-title"><span class="nx-eng-dot" style="background:{color};box-shadow:0 0 8px {color};"></span>'
            f'{html.escape(res.name)} <span class="nx-lane-role">• {html.escape(res.role)}</span></span>'
            f'<span class="nx-lane-status">{html.escape(right)}</span>'
            '</div>'
            '<div class="nx-lane-bar"><div class="nx-lane-fill"></div></div>'
            '</div>'
        )
    return (
        '<div class="nx-board">'
        '<div class="nx-board-head">'
        f'<span class="nx-thinking-star">{INLINE_STAR_SVG}</span>'
        f'<span class="nx-thinking-text">{safe_head}</span>'
        '</div>'
        f'{"".join(rows)}'
        '</div>'
    )


def reply_meta_html(badge: str, details: list[str] | None = None) -> str:
    pills = [f'<span class="nx-meta-pill">✦ {html.escape(badge)}</span>']
    for d in details or []:
        pills.append(f'<span class="nx-meta-pill">{html.escape(d)}</span>')
    return f'<div class="nx-reply-meta">{"".join(pills)}</div>'
