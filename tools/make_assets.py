#!/usr/bin/env python3
"""Deterministically generate bespoke static SVG assets for Osman Varol's GitHub profile.

Palette: Deep architectural slate (#0f151d / #0c1118) with warm amber (#f59e0b)
and signal emerald (#10b981) accents, tuned for crisp contrast on both GitHub Dark
(#0d1117) and GitHub Light (#ffffff) themes.
"""

from __future__ import annotations

import html
from pathlib import Path

FONT_SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Liberation Sans', 'DejaVu Sans', Helvetica, Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', 'Fira Code', 'Cascadia Code', ui-monospace, 'DejaVu Sans Mono', Consolas, monospace"

BG_TOP = "#0f151d"
BG_BOT = "#0b1017"
SURFACE = "#131c27"
BORDER = "#243244"
BORDER_SUB = "#1e2a39"
TEXT_HI = "#f8fafc"
TEXT_MID = "#cbd5e1"
TEXT_MUTED = "#94a3b8"
TEXT_DIM = "#64748b"
AMBER = "#f59e0b"
AMBER_SOFT = "#fbbf24"
EMERALD = "#10b981"
EMERALD_SOFT = "#34d399"
SKY = "#38bdf8"


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def make_banner() -> str:
    # Precision architectural banner (1200x340) with left executive typography and right gated-loop schematic
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="340" viewBox="0 0 1200 340" role="img" aria-label="Osman Varol — Strategic Procurement and Gated Agentic AI Systems">
  <defs>
    <linearGradient id="banner-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0f1722"/>
      <stop offset="55%" stop-color="#0d141e"/>
      <stop offset="100%" stop-color="#0a1018"/>
    </linearGradient>
    <radialGradient id="glow-amber" cx="14%" cy="18%" r="48%">
      <stop offset="0%" stop-color="#f59e0b" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#f59e0b" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow-emerald" cx="84%" cy="76%" r="45%">
      <stop offset="0%" stop-color="#10b981" stop-opacity="0.15"/>
      <stop offset="100%" stop-color="#10b981" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid-dots" width="28" height="28" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="#334155" opacity="0.42"/>
    </pattern>
    <linearGradient id="accent-bar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#f59e0b"/>
      <stop offset="52%" stop-color="#10b981"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0.2"/>
    </linearGradient>
  </defs>

  <rect x="1" y="1" width="1198" height="338" rx="18" fill="url(#banner-bg)" stroke="#243244" stroke-width="1.4"/>
  <rect x="2" y="2" width="1196" height="336" rx="17" fill="url(#grid-dots)"/>
  <rect x="2" y="2" width="1196" height="336" rx="17" fill="url(#glow-amber)"/>
  <rect x="2" y="2" width="1196" height="336" rx="17" fill="url(#glow-emerald)"/>

  <!-- Top architectural hairline accent -->
  <rect x="44" y="24" width="1112" height="2" rx="1" fill="url(#accent-bar)" opacity="0.85"/>

  <!-- Corner registration ticks -->
  <path d="M 20 34 L 20 20 L 34 20" fill="none" stroke="#475569" stroke-width="1.4"/>
  <path d="M 1180 34 L 1180 20 L 1166 20" fill="none" stroke="#475569" stroke-width="1.4"/>
  <path d="M 20 306 L 20 320 L 34 320" fill="none" stroke="#475569" stroke-width="1.4"/>
  <path d="M 1180 306 L 1180 320 L 1166 320" fill="none" stroke="#475569" stroke-width="1.4"/>

  <!-- Left Identity Block -->
  <g transform="translate(48, 52)">
    <!-- Status eyebrow pill -->
    <rect x="0" y="0" width="328" height="28" rx="14" fill="#131e2b" stroke="#26384d" stroke-width="1"/>
    <circle cx="16" cy="14" r="4.2" fill="{EMERALD}"/>
    <text x="29" y="18" fill="{EMERALD_SOFT}" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.1">EXECUTOR != EVALUATOR · BELGIUM</text>

    <!-- Main Name -->
    <text x="0" y="96" fill="{TEXT_HI}" font-family="{FONT_SANS}" font-size="56" font-weight="800" letter-spacing="-0.8">Osman Varol</text>

    <!-- Positioning Headline -->
    <text x="2" y="138" fill="{AMBER_SOFT}" font-family="{FONT_SANS}" font-size="21" font-weight="600">Strategic Procurement &amp; Gated Agentic AI Systems</text>

    <!-- Subline -->
    <text x="2" y="172" fill="{TEXT_MID}" font-family="{FONT_SANS}" font-size="16" font-weight="400">Deterministic Verification  ·  Operational Intelligence  ·  Local-First Tooling</text>

    <!-- Bottom signature metadata tags -->
    <g transform="translate(0, 206)">
      <rect x="0" y="0" width="194" height="32" rx="8" fill="#121b26" stroke="#223143" stroke-width="1"/>
      <text x="14" y="20" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="11.5">GATE:</text>
      <text x="58" y="20" fill="{EMERALD_SOFT}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">BWRAP + SEALS</text>

      <rect x="208" y="0" width="214" height="32" rx="8" fill="#121b26" stroke="#223143" stroke-width="1"/>
      <text x="222" y="20" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="11.5">FOCUS:</text>
      <text x="274" y="20" fill="{AMBER_SOFT}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">EVIDENCE-DRIVEN</text>

      <rect x="436" y="0" width="186" height="32" rx="8" fill="#121b26" stroke="#223143" stroke-width="1"/>
      <text x="450" y="20" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="11.5">HANDLE:</text>
      <text x="510" y="20" fill="{TEXT_HI}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600">@osmanvarolus-art</text>
    </g>
  </g>

  <!-- Right Architectural Schematic Panel: Gated Verification Loop -->
  <g transform="translate(768, 52)">
    <rect x="0" y="0" width="384" height="240" rx="14" fill="#0d141d" stroke="#243345" stroke-width="1.2"/>
    <rect x="0" y="0" width="384" height="34" rx="14" fill="#141f2d"/>
    <rect x="0" y="20" width="384" height="14" fill="#141f2d"/>
    <line x1="0" y1="34" x2="384" y2="34" stroke="#243345" stroke-width="1"/>

    <!-- Window chrome dots + label -->
    <circle cx="18" cy="17" r="4" fill="#475569"/>
    <circle cx="32" cy="17" r="4" fill="#475569"/>
    <circle cx="46" cy="17" r="4" fill="{EMERALD}"/>
    <text x="64" y="21" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="0.9">GATED VERIFICATION PIPELINE</text>

    <!-- 4 Pipeline Steps -->
    <!-- Step 1 -->
    <rect x="20" y="50" width="160" height="58" rx="9" fill="#131d29" stroke="#2b3c52" stroke-width="1"/>
    <rect x="20" y="58" width="3" height="42" rx="1.5" fill="{AMBER}"/>
    <text x="34" y="72" fill="{AMBER_SOFT}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">01 · PROPOSE</text>
    <text x="34" y="92" fill="{TEXT_MID}" font-family="{FONT_SANS}" font-size="12">Agent drafts diff</text>

    <!-- Arrow 1->2 -->
    <line x1="180" y1="79" x2="202" y2="79" stroke="#475569" stroke-width="1.5"/>
    <polygon points="200,75 206,79 200,83" fill="#64748b"/>

    <!-- Step 2 -->
    <rect x="206" y="50" width="158" height="58" rx="9" fill="#131d29" stroke="#2b3c52" stroke-width="1"/>
    <rect x="206" y="58" width="3" height="42" rx="1.5" fill="{SKY}"/>
    <text x="220" y="72" fill="{SKY}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">02 · SANDBOX</text>
    <text x="220" y="92" fill="{TEXT_MID}" font-family="{FONT_SANS}" font-size="12">Isolated bwrap run</text>

    <!-- Vertical connector 2->3 -->
    <line x1="285" y1="108" x2="285" y2="128" stroke="#475569" stroke-width="1.5"/>
    <polygon points="281,126 285,132 289,126" fill="#64748b"/>

    <!-- Step 3 -->
    <rect x="206" y="132" width="158" height="58" rx="9" fill="#131d29" stroke="#2b3c52" stroke-width="1"/>
    <rect x="206" y="140" width="3" height="42" rx="1.5" fill="{EMERALD}"/>
    <text x="220" y="154" fill="{EMERALD_SOFT}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">03 · EVALUATE</text>
    <text x="220" y="174" fill="{TEXT_MID}" font-family="{FONT_SANS}" font-size="12">Independent audit</text>

    <!-- Arrow 3->4 -->
    <line x1="206" y1="161" x2="184" y2="161" stroke="#475569" stroke-width="1.5"/>
    <polygon points="186,157 180,161 186,165" fill="#64748b"/>

    <!-- Step 4 -->
    <rect x="20" y="132" width="160" height="58" rx="9" fill="#11221e" stroke="#1e5143" stroke-width="1.1"/>
    <rect x="20" y="140" width="3" height="42" rx="1.5" fill="{EMERALD}"/>
    <text x="34" y="154" fill="{EMERALD_SOFT}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">04 · SEALED</text>
    <text x="34" y="174" fill="{TEXT_HI}" font-family="{FONT_SANS}" font-size="12" font-weight="600">Receipt + rollback</text>

    <!-- Bottom status strip -->
    <line x1="20" y1="204" x2="364" y2="204" stroke="#1e2a39" stroke-width="1"/>
    <circle cx="28" cy="222" r="3.5" fill="{EMERALD}"/>
    <text x="40" y="226" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="10.5">VERDICT: DETERMINISTIC</text>
    <text x="364" y="226" text-anchor="end" fill="{AMBER_SOFT}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">GATE ACTIVE</text>
  </g>
</svg>
"""


def make_button(label: str, sub: str, accent: str, icon_svg: str, aria: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="224" height="54" viewBox="0 0 224 54" role="img" aria-label="{esc(aria)}">
  <defs>
    <linearGradient id="btn-bg-{esc(label.lower())}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#141e2b"/>
      <stop offset="100%" stop-color="#0e151f"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="222" height="52" rx="12" fill="url(#btn-bg-{esc(label.lower())})" stroke="#263649" stroke-width="1.2"/>
  <rect x="1" y="11" width="3.5" height="32" rx="1.75" fill="{accent}"/>
  <g transform="translate(18, 15)">
    {icon_svg}
  </g>
  <text x="54" y="25" fill="{TEXT_HI}" font-family="{FONT_SANS}" font-size="14" font-weight="700">{esc(label)}</text>
  <text x="54" y="41" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="10.5">{esc(sub)}</text>
  <text x="206" y="32" text-anchor="end" fill="{accent}" font-family="{FONT_MONO}" font-size="14" font-weight="700">→</text>
</svg>
"""


def make_divider() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="24" viewBox="0 0 1200 24" role="img" aria-label="Section divider">
  <defs>
    <linearGradient id="div-l" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#475569" stop-opacity="0"/>
      <stop offset="100%" stop-color="#475569" stop-opacity="0.65"/>
    </linearGradient>
    <linearGradient id="div-r" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#475569" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#475569" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="0" y="11.5" width="582" height="1.2" fill="url(#div-l)"/>
  <polygon points="600,6 606,12 600,18 594,12" fill="#f59e0b"/>
  <rect x="618" y="11.5" width="582" height="1.2" fill="url(#div-r)"/>
</svg>
"""


def make_section_header(index: str, title: str, subtitle: str, accent: str) -> str:
    # Self-contained dark slate badge pill on left + mid-slate rule so it stays 100% legible on BOTH Dark and Light GitHub themes!
    badge_w = max(210, 88 + len(title) * 11)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="44" viewBox="0 0 1200 44" role="img" aria-label="{esc(title)}">
  <defs>
    <linearGradient id="rule-{esc(index)}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.75"/>
      <stop offset="35%" stop-color="#475569" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="#475569" stop-opacity="0.08"/>
    </linearGradient>
  </defs>
  <rect x="0" y="6" width="{badge_w}" height="32" rx="8" fill="#0f1620" stroke="#263649" stroke-width="1.1"/>
  <rect x="0" y="12" width="3.5" height="20" rx="1.75" fill="{accent}"/>
  <text x="16" y="26" fill="{accent}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">{esc(index)}</text>
  <text x="44" y="27" fill="{TEXT_HI}" font-family="{FONT_SANS}" font-size="14" font-weight="700" letter-spacing="0.9">{esc(title.upper())}</text>
  <rect x="{badge_w + 14}" y="21.5" width="{1200 - badge_w - 14}" height="1.4" fill="url(#rule-{esc(index)})"/>
  <rect x="920" y="10" width="280" height="24" rx="6" fill="#0f1620" stroke="#223143" stroke-width="1"/>
  <text x="1186" y="26" text-anchor="end" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="10.5">{esc(subtitle)}</text>
</svg>
"""


def make_about() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="278" viewBox="0 0 1200 278" role="img" aria-label="About Osman Varol">
  <defs>
    <linearGradient id="bg-about" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{BG_TOP}"/>
      <stop offset="100%" stop-color="{BG_BOT}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="276" rx="14" fill="url(#bg-about)" stroke="{BORDER}" stroke-width="1.2"/>

  <!-- Left Narrative Column -->
  <g transform="translate(36, 36)">
    <text x="0" y="16" fill="{AMBER_SOFT}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="1.2">EXECUTIVE ENGINEERING BRIEF</text>

    <text x="0" y="54" fill="{TEXT_HI}" font-family="{FONT_SANS}" font-size="18.5" font-weight="600">I build deterministic, evidence-grounded AI systems that survive real operational scrutiny.</text>

    <text x="0" y="94" fill="{TEXT_MID}" font-family="{FONT_SANS}" font-size="15.5">My background combines strategic procurement, supply-chain economics, and hands-on systems engineering.</text>
    <text x="0" y="120" fill="{TEXT_MID}" font-family="{FONT_SANS}" font-size="15.5">Rather than shipping unverified demos, I turn complex operational workflows — vendor analytics, reconciliation,</text>
    <text x="0" y="146" fill="{TEXT_MID}" font-family="{FONT_SANS}" font-size="15.5">code evaluation, and decision support — into auditable, local-first software with hard safety boundaries.</text>

    <line x1="0" y1="174" x2="780" y2="174" stroke="{BORDER_SUB}" stroke-width="1"/>

    <text x="0" y="204" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="12">CORE THESIS:</text>
    <text x="104" y="204" fill="{EMERALD_SOFT}" font-family="{FONT_SANS}" font-size="14.5" font-weight="600">Speed from language models; trust strictly from isolated sandboxes, proofs, and deterministic gates.</text>
  </g>

  <!-- Right Spec Column -->
  <g transform="translate(860, 28)">
    <rect x="0" y="0" width="306" height="222" rx="12" fill="{SURFACE}" stroke="#223143" stroke-width="1"/>
    <text x="20" y="28" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.1">OPERATOR PROFILE</text>
    <line x1="20" y1="40" x2="286" y2="40" stroke="{BORDER_SUB}" stroke-width="1"/>

    <text x="20" y="68" fill="{TEXT_DIM}" font-family="{FONT_MONO}" font-size="10.5">LOCATION</text>
    <text x="286" y="68" text-anchor="end" fill="{TEXT_HI}" font-family="{FONT_SANS}" font-size="13.5" font-weight="600">Belgium (EU)</text>

    <line x1="20" y1="84" x2="286" y2="84" stroke="{BORDER_SUB}" stroke-width="1"/>
    <text x="20" y="110" fill="{TEXT_DIM}" font-family="{FONT_MONO}" font-size="10.5">DOMAIN</text>
    <text x="286" y="110" text-anchor="end" fill="{AMBER_SOFT}" font-family="{FONT_SANS}" font-size="13.5" font-weight="600">Procurement &amp; Agentic AI</text>

    <line x1="20" y1="126" x2="286" y2="126" stroke="{BORDER_SUB}" stroke-width="1"/>
    <text x="20" y="152" fill="{TEXT_DIM}" font-family="{FONT_MONO}" font-size="10.5">ARCHITECTURE</text>
    <text x="286" y="152" text-anchor="end" fill="{EMERALD_SOFT}" font-family="{FONT_SANS}" font-size="13.5" font-weight="600">Local-First · Verifiable</text>

    <line x1="20" y1="168" x2="286" y2="168" stroke="{BORDER_SUB}" stroke-width="1"/>
    <text x="20" y="196" fill="{TEXT_DIM}" font-family="{FONT_MONO}" font-size="10.5">DISCIPLINE</text>
    <text x="286" y="196" text-anchor="end" fill="{TEXT_HI}" font-family="{FONT_MONO}" font-size="12" font-weight="700">EXECUTOR != EVALUATOR</text>
  </g>
</svg>
"""


def make_principles() -> str:
    pillars = [
        (
            "01",
            "Models Propose, Gates Decide",
            AMBER,
            "LLMs generate plans and diffs; deterministic",
            "seals, schemas, and automated checks hold",
            "sole authority over what actually ships.",
        ),
        (
            "02",
            "Isolated Execution, Independent Review",
            EMERALD,
            "Work executes inside bwrap sandboxes and",
            "separate git worktrees; a distinct evaluator",
            "audits test integrity before merge.",
        ),
        (
            "03",
            "Reversible Delivery &amp; Evidence Receipts",
            SKY,
            "Every change lands with machine-verifiable",
            "receipts, checksums, and a one-command undo",
            "path — never unverified claims.",
        ),
    ]

    cards = []
    cw = 370
    gap = 18
    sx = 27
    for idx, (num, title, accent, l1, l2, l3) in enumerate(pillars):
        x = sx + idx * (cw + gap)
        cards.append(
            f"""  <g transform="translate({x}, 24)">
    <rect x="0" y="0" width="{cw}" height="148" rx="11" fill="{SURFACE}" stroke="#223143" stroke-width="1"/>
    <rect x="0" y="0" width="{cw}" height="3" rx="1.5" fill="{accent}"/>
    <text x="20" y="30" fill="{accent}" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.1">PILLAR {num}</text>
    <text x="20" y="56" fill="{TEXT_HI}" font-family="{FONT_SANS}" font-size="15.5" font-weight="700">{title}</text>
    <text x="20" y="86" fill="{TEXT_MID}" font-family="{FONT_SANS}" font-size="13">{l1}</text>
    <text x="20" y="106" fill="{TEXT_MID}" font-family="{FONT_SANS}" font-size="13">{l2}</text>
    <text x="20" y="126" fill="{TEXT_MID}" font-family="{FONT_SANS}" font-size="13">{l3}</text>
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="196" viewBox="0 0 1200 196" role="img" aria-label="Engineering principles: Models Propose Gates Decide, Isolated Execution Independent Review, Reversible Delivery and Evidence Receipts">
  <defs>
    <linearGradient id="bg-prin" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{BG_TOP}"/>
      <stop offset="100%" stop-color="{BG_BOT}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="194" rx="14" fill="url(#bg-prin)" stroke="{BORDER}" stroke-width="1.2"/>
{"".join(cards)}
</svg>
"""


def make_focus() -> str:
    tracks = [
        (
            "ACTIVE TRACK 01",
            AMBER,
            "Gated Autonomous Coding Workflows (EXECUTOR != EVALUATOR)",
            "Designing isolated multi-agent delivery loops with bwrap sandboxing, independent test-integrity auditing, and SQLite failure memory.",
        ),
        (
            "ACTIVE TRACK 02",
            EMERALD,
            "Local-First Operational & Procurement Intelligence",
            "Connecting purchasing, ERP/Odoo datasets, invoice reconciliation, and supplier anomalies into verifiable, private decision engines.",
        ),
        (
            "ACTIVE TRACK 03",
            SKY,
            "Deterministic Verification & Lightweight Developer Tooling",
            "Shipping zero-bloat single-file browser utilities, release gates, reverse-engineering harnesses, and compact local LLM benchmarks.",
        ),
    ]

    rows = []
    for idx, (badge, accent, title, desc) in enumerate(tracks):
        y = 24 + idx * 74
        rows.append(
            f"""  <g transform="translate(28, {y})">
    <rect x="0" y="0" width="1144" height="62" rx="10" fill="{SURFACE}" stroke="#223143" stroke-width="1"/>
    <rect x="0" y="10" width="3.5" height="42" rx="1.75" fill="{accent}"/>
    <rect x="18" y="17" width="132" height="28" rx="6" fill="#0d141d" stroke="#253548" stroke-width="1"/>
    <circle cx="31" cy="31" r="3.5" fill="{accent}"/>
    <text x="42" y="35" fill="{accent}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">{esc(badge)}</text>
    <text x="168" y="27" fill="{TEXT_HI}" font-family="{FONT_SANS}" font-size="15.5" font-weight="700">{esc(title)}</text>
    <text x="168" y="48" fill="{TEXT_MID}" font-family="{FONT_SANS}" font-size="13">{esc(desc)}</text>
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="258" viewBox="0 0 1200 258" role="img" aria-label="Current engineering focus areas">
  <defs>
    <linearGradient id="bg-focus" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{BG_TOP}"/>
      <stop offset="100%" stop-color="{BG_BOT}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="256" rx="14" fill="url(#bg-focus)" stroke="{BORDER}" stroke-width="1.2"/>
{"".join(rows)}
</svg>
"""


def make_project_card(
    slug: str,
    title: str,
    category: str,
    lang: str,
    lang_color: str,
    accent: str,
    desc_lines: list[str],
    tags: list[str],
) -> str:
    tag_chunks = []
    tx = 22
    for t in tags:
        tw = max(56, len(t) * 7 + 18)
        tag_chunks.append(
            f'<rect x="{tx}" y="174" width="{tw}" height="24" rx="6" fill="#0d141d" stroke="#253548" stroke-width="1"/>'
            f'<text x="{tx + tw / 2:.1f}" y="190" text-anchor="middle" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="10">{esc(t)}</text>'
        )
        tx += tw + 8

    desc_svg = "\n".join(
        f'  <text x="22" y="{104 + i * 20}" fill="{TEXT_MID}" font-family="{FONT_SANS}" font-size="13">{esc(line)}</text>'
        for i, line in enumerate(desc_lines[:3])
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="380" height="224" viewBox="0 0 380 224" role="img" aria-label="{esc(title)} — {esc(' '.join(desc_lines))}">
  <defs>
    <linearGradient id="bg-card-{esc(slug)}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#111924"/>
      <stop offset="100%" stop-color="#0c1118"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="378" height="222" rx="14" fill="url(#bg-card-{esc(slug)})" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="1" y="1" width="378" height="3.5" rx="1.75" fill="{accent}"/>

  <!-- Category & Language Header -->
  <rect x="22" y="20" width="{max(92, len(category) * 7 + 22)}" height="24" rx="6" fill="#162130" stroke="#26384d" stroke-width="1"/>
  <text x="33" y="36" fill="{accent}" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="0.8">{esc(category)}</text>

  <circle cx="{358 - len(lang) * 7.2 - 12:.1f}" cy="32" r="4.5" fill="{lang_color}"/>
  <text x="358" y="36" text-anchor="end" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="11" font-weight="600">{esc(lang)}</text>

  <!-- Repo Title -->
  <text x="22" y="76" fill="{TEXT_HI}" font-family="{FONT_SANS}" font-size="20" font-weight="700">{esc(title)}</text>

  <!-- Wrapped Description -->
{desc_svg}

  <line x1="22" y1="162" x2="358" y2="162" stroke="{BORDER_SUB}" stroke-width="1"/>
  {"".join(tag_chunks)}
  <text x="358" y="190" text-anchor="end" fill="{accent}" font-family="{FONT_MONO}" font-size="12" font-weight="700">OPEN →</text>
</svg>
"""


def make_stack() -> str:
    columns = [
        (
            "CORE SYSTEMS & RUNTIME",
            AMBER,
            [
                ("Python", "Automation, evaluators & data pipelines"),
                ("SQLite", "Failure memory & local state ledgers"),
                ("Linux / Hyprland", "Primary engineering workstation"),
                ("Git Worktrees", "Parallel isolated agent branches"),
            ],
        ),
        (
            "ISOLATION & VERIFICATION",
            EMERALD,
            [
                ("Bubblewrap (bwrap)", "Unprivileged execution sandboxes"),
                ("Playwright", "Deterministic UI & browser verification"),
                ("GitHub Actions", "Automated stats & CI verification"),
                ("Evidence Receipts", "Checksums, manifests & clean undo"),
            ],
        ),
        (
            "AI, WEB & OPERATIONS",
            SKY,
            [
                ("Local LLMs / Routing", "Multi-model routing & edge inference"),
                ("Three.js / Web", "Single-file HTML & interactive visuals"),
                ("Odoo / ERP Analytics", "Procurement & margin intelligence"),
                ("Graph Reconciliation", "Record linkage & anomaly detection"),
            ],
        ),
    ]

    col_svgs = []
    cw = 370
    gap = 18
    sx = 27
    for c_idx, (heading, accent, items) in enumerate(columns):
        cx = sx + c_idx * (cw + gap)
        item_chunks = []
        for r_idx, (name, sub) in enumerate(items):
            iy = 52 + r_idx * 54
            item_chunks.append(
                f"""    <rect x="14" y="{iy}" width="{cw - 28}" height="46" rx="8" fill="#0d141d" stroke="#1f2d3f" stroke-width="1"/>
    <circle cx="28" cy="{iy + 23}" r="3.5" fill="{accent}"/>
    <text x="40" y="{iy + 19}" fill="{TEXT_HI}" font-family="{FONT_SANS}" font-size="13.5" font-weight="700">{esc(name)}</text>
    <text x="40" y="{iy + 36}" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="10">{esc(sub)}</text>"""
            )
        col_svgs.append(
            f"""  <g transform="translate({cx}, 22)">
    <rect x="0" y="0" width="{cw}" height="278" rx="12" fill="{SURFACE}" stroke="#223143" stroke-width="1"/>
    <rect x="0" y="0" width="{cw}" height="3" rx="1.5" fill="{accent}"/>
    <text x="16" y="32" fill="{accent}" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.0">{esc(heading)}</text>
{"".join(item_chunks)}
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="322" viewBox="0 0 1200 322" role="img" aria-label="Technical stack and engineering toolbox">
  <defs>
    <linearGradient id="bg-stack" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{BG_TOP}"/>
      <stop offset="100%" stop-color="{BG_BOT}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="320" rx="14" fill="url(#bg-stack)" stroke="{BORDER}" stroke-width="1.2"/>
{"".join(col_svgs)}
</svg>
"""


def make_footer() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="142" viewBox="0 0 1200 142" role="img" aria-label="Models propose, deterministic gates decide.">
  <defs>
    <linearGradient id="bg-footer" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0d141d"/>
      <stop offset="50%" stop-color="#111a26"/>
      <stop offset="100%" stop-color="#0d141d"/>
    </linearGradient>
    <linearGradient id="foot-rule" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#f59e0b" stop-opacity="0"/>
      <stop offset="30%" stop-color="#f59e0b"/>
      <stop offset="70%" stop-color="#10b981"/>
      <stop offset="100%" stop-color="#10b981" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="140" rx="14" fill="url(#bg-footer)" stroke="{BORDER}" stroke-width="1.2"/>
  <rect x="120" y="20" width="960" height="1.8" rx="1" fill="url(#foot-rule)" opacity="0.85"/>

  <text x="600" y="64" text-anchor="middle" fill="{TEXT_HI}" font-family="{FONT_SANS}" font-size="22" font-weight="700" letter-spacing="0.2">Models propose. Deterministic gates decide.</text>
  <text x="600" y="94" text-anchor="middle" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="11.5" letter-spacing="1.0">OSMAN VAROL  ·  BELGIUM  ·  LOCAL-FIRST AGENTIC SYSTEMS &amp; OPERATIONAL INTELLIGENCE</text>
  <text x="600" y="120" text-anchor="middle" fill="{TEXT_DIM}" font-family="{FONT_MONO}" font-size="10">SELF-HOSTED SVG ARCHITECTURE · NIGHTLY GITHUB ACTIONS TELEMETRY · ZERO EXTERNAL WIDGET DEPENDENCIES</text>
</svg>
"""


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    assets_dir = repo_root / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    # Icons (24x24 clean geometric paths)
    icon_github = (
        '<path d="M12 1.5C6.2 1.5 1.5 6.2 1.5 12c0 4.6 3 8.5 7.2 9.9.5.1.7-.2.7-.5v-1.9'
        'c-2.9.6-3.5-1.2-3.5-1.2-.5-1.2-1.2-1.5-1.2-1.5-1-.7.1-.7.1-.7 1.1.1 1.6 1.1 1.6 1.1'
        ' 1 1.6 2.5 1.1 3.1.9.1-.7.4-1.1.7-1.4-2.3-.3-4.8-1.2-4.8-5.2 0-1.1.4-2.1 1.1-2.8'
        '-.1-.3-.5-1.3.1-2.8 0 0 .9-.3 2.9 1.1.8-.2 1.8-.4 2.7-.4.9 0 1.8.1 2.7.4 2-1.4 2.9-1.1'
        ' 2.9-1.1.6 1.5.2 2.5.1 2.8.7.7 1.1 1.7 1.1 2.8 0 4-2.5 4.9-4.8 5.2.4.3.7 1 .7 2v2.9'
        'c0 .3.2.6.7.5 4.2-1.4 7.2-5.3 7.2-9.9C22.5 6.2 17.8 1.5 12 1.5z" fill="#f8fafc"/>'
    )
    icon_linkedin = (
        '<rect x="2" y="2" width="20" height="20" rx="4" fill="none" stroke="#38bdf8" stroke-width="1.8"/>'
        '<circle cx="7.5" cy="8" r="1.4" fill="#38bdf8"/>'
        '<line x1="7.5" y1="11" x2="7.5" y2="17" stroke="#38bdf8" stroke-width="2" stroke-linecap="round"/>'
        '<path d="M11.5 17v-6m0 2c0-1.4 1.1-2.2 2.4-2.2 1.4 0 2.3.9 2.3 2.4V17" fill="none" stroke="#38bdf8" stroke-width="2" stroke-linecap="round"/>'
    )
    icon_cv = (
        '<rect x="4" y="2" width="16" height="20" rx="2.5" fill="none" stroke="#f59e0b" stroke-width="1.8"/>'
        '<line x1="8" y1="8" x2="16" y2="8" stroke="#fbbf24" stroke-width="1.7" stroke-linecap="round"/>'
        '<line x1="8" y1="12" x2="16" y2="12" stroke="#cbd5e1" stroke-width="1.5" stroke-linecap="round"/>'
        '<line x1="8" y1="16" x2="13" y2="16" stroke="#cbd5e1" stroke-width="1.5" stroke-linecap="round"/>'
    )
    icon_mail = (
        '<rect x="2" y="4.5" width="20" height="15" rx="2.5" fill="none" stroke="#10b981" stroke-width="1.8"/>'
        '<path d="M3.5 6.5 L12 13 L20.5 6.5" fill="none" stroke="#34d399" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
    )

    files: dict[str, str] = {
        "banner.svg": make_banner(),
        "btn-github.svg": make_button("GitHub", "@osmanvarolus-art", AMBER, icon_github, "GitHub profile"),
        "btn-linkedin.svg": make_button("LinkedIn", "/in/osman-varol", SKY, icon_linkedin, "LinkedIn profile"),
        "btn-cv.svg": make_button("Interactive CV", "osmanvarolus-art/cv-en", AMBER_SOFT, icon_cv, "Interactive CV"),
        "btn-mail.svg": make_button("Email", "osmanvarol@protonmail", EMERALD, icon_mail, "Email Osman Varol"),
        "divider.svg": make_divider(),
        "h-about.svg": make_section_header("01", "About", "EXECUTIVE PROFILE & PRINCIPLES", AMBER),
        "h-focus.svg": make_section_header("02", "Current Focus", "ACTIVE ENGINEERING TRACKS", EMERALD),
        "h-projects.svg": make_section_header("03", "Selected Open Source", "6 PUBLIC FLAGSHIP REPOSITORIES", AMBER),
        "h-activity.svg": make_section_header("04", "Live GitHub Activity", "NIGHTLY ACTIONS · ZERO 3RD-PARTY", EMERALD),
        "h-stack.svg": make_section_header("05", "Engineering Toolbox", "SYSTEMS · SANDBOXES · ANALYTICS", SKY),
        "h-connect.svg": make_section_header("06", "Connect", "BELGIUM · DIRECT CHANNELS", AMBER),
        "about.svg": make_about(),
        "principles.svg": make_principles(),
        "focus.svg": make_focus(),
        "card-agent-release-gate.svg": make_project_card(
            "arg",
            "agent-release-gate",
            "VERIFICATION GATE",
            "Python",
            AMBER,
            EMERALD,
            [
                "Independent bwrap-sandboxed verification",
                "and test-integrity auditing for AI-assisted",
                "code changes before merge.",
            ],
            ["bwrap", "audit", "gates"],
        ),
        "card-myjobseeker-free.svg": make_project_card(
            "mjs",
            "myjobseeker-free",
            "LOCAL APPLICATION STUDIO",
            "Python",
            AMBER,
            AMBER,
            [
                "Local evidence-grounded job application,",
                "fit check, and CV/cover-letter studio built",
                "to state strictly verified facts.",
            ],
            ["local-first", "grounded", "MIT"],
        ),
        "card-issue-sieve.svg": make_project_card(
            "sieve",
            "issue-sieve",
            "BROWSER TRIAGE ENGINE",
            "HTML",
            "#fb7185",
            SKY,
            [
                "Single-file browser GitHub issue and PR",
                "triage engine that runs in under a second",
                "and learns from your corrections.",
            ],
            ["single-file", "zero-server"],
        ),
        "card-ideaforge-public.svg": make_project_card(
            "ideaforge",
            "IdeaForge-public",
            "DECISION ENGINE",
            "Python",
            AMBER,
            AMBER_SOFT,
            [
                "Founder research and decision engine",
                "grounded in real outcomes, scoring",
                "hypotheses against live evidence.",
            ],
            ["research", "outcomes"],
        ),
        "card-ov-rea.svg": make_project_card(
            "ovrea",
            "ov-rea",
            "AGENTIC REVERSE ENG",
            "TypeScript",
            SKY,
            EMERALD,
            [
                "Reverse-engineer apps, packaged bundles,",
                "and native binaries with structured agent",
                "workflows and runtime inspection.",
            ],
            ["agents", "analysis"],
        ),
        "card-smolmaxxing.svg": make_project_card(
            "smol",
            "smolmaxxing",
            "COMPACT LOCAL LLMS",
            "C",
            "#94a3b8",
            SKY,
            [
                "Running capable language models on the",
                "smallest possible local hardware with",
                "tight memory and latency budgets.",
            ],
            ["edge-llm", "efficiency"],
        ),
        "stack.svg": make_stack(),
        "footer.svg": make_footer(),
    }

    for fname, content in files.items():
        (assets_dir / fname).write_text(content, encoding="utf-8")

    print(f"GENERATED {len(files)} STATIC SVG ASSETS -> {assets_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
