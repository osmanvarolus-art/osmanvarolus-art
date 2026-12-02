#!/usr/bin/env python3
"""Generate all 5 live GitHub profile activity SVGs from public GitHub GraphQL + REST APIs.

Outputs under assets/generated/:
  - stats.svg   (public repos, stars, 1-year commits, followers)
  - views.svg   (rolling repository views backed by data/traffic.json; graceful fallback)
  - contrib.svg (52-week contribution heatmap from GraphQL contributionCalendar)
  - snake.svg   (pure CSS/SVG animated contribution snake eating active cells)
  - langs.svg   (language footprint across public non-fork repositories)

Python 3 standard library only — zero external packages or third-party widget hosts.
Strictly excludes private repositories even when an authenticated token is present.
"""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

USERNAME = os.environ.get("GITHUB_PROFILE_USER", "osmanvarolus-art").strip() or "osmanvarolus-art"
API_BASE = "https://api.github.com"

FONT_SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Liberation Sans', 'DejaVu Sans', Helvetica, Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', 'Fira Code', 'Cascadia Code', ui-monospace, 'DejaVu Sans Mono', Consolas, monospace"

LANG_COLORS: dict[str, str] = {
    "Python": "#f59e0b",
    "TypeScript": "#38bdf8",
    "JavaScript": "#fbbf24",
    "HTML": "#fb7185",
    "CSS": "#a78bfa",
    "Shell": "#10b981",
    "C": "#94a3b8",
    "C++": "#60a5fa",
    "Rust": "#f97316",
    "Go": "#22d3ee",
    "SQL": "#34d399",
    "Dockerfile": "#2dd4bf",
    "Makefile": "#cbd5e1",
}

HEAT_LEVELS: dict[str, str] = {
    "NONE": "#16202c",
    "FIRST_QUARTILE": "#14433a",
    "SECOND_QUARTILE": "#107058",
    "THIRD_QUARTILE": "#10b981",
    "FOURTH_QUARTILE": "#f59e0b",
}


def resolve_token() -> str:
    for env_key in ("TRAFFIC_TOKEN", "GITHUB_TOKEN", "GH_TOKEN"):
        val = os.environ.get(env_key, "").strip()
        if val:
            return val
    # Local convenience when generating preview snapshots before commit
    try:
        r = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, timeout=3)
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout.strip()
    except Exception:
        pass
    return ""


def api_request(url: str, token: str, payload: dict[str, Any] | None = None) -> Any:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "osmanvarolus-art-profile-generator/1.0",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_graphql_contributions(username: str, token: str) -> dict[str, Any]:
    if not token:
        return {}
    query = """
    query($login: String!) {
      user(login: $login) {
        followers { totalCount }
        contributionsCollection {
          totalCommitContributions
          totalPullRequestContributions
          totalIssueContributions
          totalRepositoryContributions
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                date
                contributionCount
                contributionLevel
              }
            }
          }
        }
      }
    }
    """
    try:
        res = api_request(f"{API_BASE}/graphql", token, {"query": query, "variables": {"login": username}})
        user = (res.get("data") or {}).get("user") or {}
        cc = user.get("contributionsCollection") or {}
        cal = cc.get("contributionCalendar") or {}
        return {
            "followers": int((user.get("followers") or {}).get("totalCount") or 0),
            "commits": int(cc.get("totalCommitContributions") or 0),
            "prs": int(cc.get("totalPullRequestContributions") or 0),
            "issues": int(cc.get("totalIssueContributions") or 0),
            "created_repos": int(cc.get("totalRepositoryContributions") or 0),
            "total_contributions": int(cal.get("totalContributions") or 0),
            "weeks": cal.get("weeks") or [],
        }
    except Exception:
        return {}


def fetch_public_repos(username: str, token: str) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    user = api_request(f"{API_BASE}/users/{username}", token)
    repos: list[dict[str, Any]] = []
    page = 1
    while page <= 10:
        batch = api_request(
            f"{API_BASE}/users/{username}/repos?type=owner&sort=pushed&per_page=100&page={page}",
            token,
        )
        if not batch:
            break
        for r in batch:
            # Strict public-only boundary even with authenticated token
            if r.get("private") is True:
                continue
            repos.append(r)
        if len(batch) < 100:
            break
        page += 1
    return user, repos


def fetch_language_breakdown(repos: list[dict[str, Any]], username: str, token: str) -> tuple[list[dict[str, Any]], int, int]:
    lang_bytes: dict[str, int] = {}
    scanned = 0
    for r in repos:
        if r.get("fork") or r.get("archived"):
            continue
        if str(r.get("name", "")).lower() == username.lower():
            continue
        lurl = r.get("languages_url")
        if not lurl:
            continue
        try:
            data = api_request(lurl, token)
            if isinstance(data, dict) and data:
                scanned += 1
                for lang, nbytes in data.items():
                    if isinstance(nbytes, int) and nbytes > 0:
                        lang_bytes[lang] = lang_bytes.get(lang, 0) + nbytes
        except Exception:
            continue

    total_bytes = sum(lang_bytes.values())
    ranked = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)
    top_langs: list[dict[str, Any]] = []
    if total_bytes > 0:
        for lang, nbytes in ranked[:8]:
            pct = round((nbytes / total_bytes) * 100.0, 1)
            if pct < 0.1:
                continue
            top_langs.append(
                {
                    "name": lang,
                    "bytes": nbytes,
                    "pct": pct,
                    "color": LANG_COLORS.get(lang, "#64748b"),
                }
            )
        shown = sum(x["bytes"] for x in top_langs)
        rem = total_bytes - shown
        if rem > 0 and round((rem / total_bytes) * 100.0, 1) >= 0.1:
            top_langs.append(
                {
                    "name": "Other",
                    "bytes": rem,
                    "pct": round((rem / total_bytes) * 100.0, 1),
                    "color": "#475569",
                }
            )
    return top_langs, scanned, total_bytes


def update_rolling_traffic(
    traffic_file: Path,
    username: str,
    repos: list[dict[str, Any]],
    token: str,
) -> dict[str, Any]:
    existing: dict[str, Any] = {}
    if traffic_file.is_file():
        try:
            existing = json.loads(traffic_file.read_text(encoding="utf-8"))
        except Exception:
            existing = {}

    daily_by_repo: dict[str, dict[str, dict[str, int]]] = existing.get("repos") or {}
    public_original = [r for r in repos if not r.get("fork") and not r.get("archived")]

    accessible = 0
    denied = 0
    window_14d_views = 0
    window_14d_uniques = 0

    if token:
        for r in public_original:
            rname = str(r.get("name") or "")
            if not rname:
                continue
            try:
                tv = api_request(f"{API_BASE}/repos/{username}/{rname}/traffic/views", token)
                accessible += 1
                window_14d_views += int(tv.get("count") or 0)
                window_14d_uniques += int(tv.get("uniques") or 0)
                repo_days = daily_by_repo.setdefault(rname, {})
                for bucket in tv.get("views") or []:
                    day_key = str(bucket.get("timestamp") or "")[:10]
                    if not day_key:
                        continue
                    prev = repo_days.get(day_key) or {"count": 0, "uniques": 0}
                    repo_days[day_key] = {
                        "count": max(int(prev.get("count") or 0), int(bucket.get("count") or 0)),
                        "uniques": max(int(prev.get("uniques") or 0), int(bucket.get("uniques") or 0)),
                    }
            except urllib.error.HTTPError as exc:
                if exc.code in (401, 403):
                    denied += 1
                    # Stop hammering once we know the token lacks push/traffic scope
                    if denied >= 2 and accessible == 0:
                        break
            except Exception:
                continue

    # Aggregate rolling daily totals across all tracked public repos
    daily_totals: dict[str, dict[str, int]] = {}
    for repo_days in daily_by_repo.values():
        for day_key, vals in repo_days.items():
            agg = daily_totals.setdefault(day_key, {"count": 0, "uniques": 0})
            agg["count"] += int(vals.get("count") or 0)
            agg["uniques"] += int(vals.get("uniques") or 0)

    cumulative_views = sum(v["count"] for v in daily_totals.values())
    cumulative_uniques = sum(v["uniques"] for v in daily_totals.values())
    tracking_started = min(daily_totals.keys()) if daily_totals else dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")

    status = "live" if accessible > 0 else "scope_fallback"
    state = {
        "schema_version": 1,
        "username": username,
        "status": status,
        "updated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "tracking_started": tracking_started,
        "repos_accessible": accessible,
        "public_original_count": len(public_original),
        "window_14d_views": window_14d_views,
        "window_14d_uniques": window_14d_uniques,
        "cumulative_views": cumulative_views,
        "cumulative_uniques": cumulative_uniques,
        "daily_totals": dict(sorted(daily_totals.items())[-30:]),
        "repos": daily_by_repo,
    }
    traffic_file.parent.mkdir(parents=True, exist_ok=True)
    traffic_file.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return state


def fmt_bytes(nbytes: int) -> str:
    if nbytes >= 1_000_000:
        return f"{nbytes / 1_000_000:.2f} MB"
    if nbytes >= 1_000:
        return f"{nbytes / 1_000:.1f} KB"
    return f"{nbytes} B"


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def render_stats_svg(
    username: str,
    repos: list[dict[str, Any]],
    gql: dict[str, Any],
    user: dict[str, Any],
    gen_utc: str,
) -> str:
    original_count = sum(1 for r in repos if not r.get("fork"))
    fork_count = sum(1 for r in repos if r.get("fork"))
    total_stars = sum(int(r.get("stargazers_count") or 0) for r in repos)
    total_forks_earned = sum(int(r.get("forks_count") or 0) for r in repos)
    commits_1y = gql.get("commits")
    prs_1y = gql.get("prs", 0)
    issues_1y = gql.get("issues", 0)
    followers = int(user.get("followers") or gql.get("followers") or 0)
    member_since = str(user.get("created_at") or "")[:7] or "—"

    commits_val = str(commits_1y) if commits_1y is not None else "—"
    commits_sub = f"{prs_1y} PRs · {issues_1y} issues (12m)" if commits_1y is not None else "connect token for GraphQL"

    tiles = [
        ("PUBLIC REPOS", str(len(repos)), f"{original_count} original · {fork_count} forks", "#f59e0b"),
        ("STARS EARNED", str(total_stars), f"{total_forks_earned} external forks", "#10b981"),
        ("12M COMMITS", commits_val, commits_sub, "#38bdf8"),
        ("FOLLOWERS", str(followers), f"active on GitHub since {member_since}", "#a78bfa"),
    ]

    tile_w = 272
    tile_h = 84
    gap = 16
    start_x = 32
    y_top = 52
    chunks = []
    for i, (lbl, val, sub, acc) in enumerate(tiles):
        tx = start_x + i * (tile_w + gap)
        chunks.append(
            f"""  <g transform="translate({tx}, {y_top})">
    <rect x="0" y="0" width="{tile_w}" height="{tile_h}" rx="10" fill="#131c27" stroke="#223042" stroke-width="1"/>
    <rect x="0" y="14" width="3" height="56" rx="1.5" fill="{acc}"/>
    <text x="16" y="24" fill="#94a3b8" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="1.2">{esc(lbl)}</text>
    <text x="16" y="55" fill="#f8fafc" font-family="{FONT_SANS}" font-size="26" font-weight="700">{esc(val)}</text>
    <text x="16" y="73" fill="#64748b" font-family="{FONT_MONO}" font-size="10.5">{esc(sub)}</text>
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="156" viewBox="0 0 1200 156" role="img" aria-label="Public GitHub metrics for {esc(username)}">
  <defs>
    <linearGradient id="bg-stats" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0f151d"/>
      <stop offset="100%" stop-color="#0c1118"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="154" rx="14" fill="url(#bg-stats)" stroke="#243244" stroke-width="1.2"/>
  <circle cx="38" cy="28" r="4.5" fill="#10b981"/>
  <text x="52" y="32" fill="#e2e8f0" font-family="{FONT_MONO}" font-size="12" font-weight="600" letter-spacing="1.1">PUBLIC GITHUB TELEMETRY · @{esc(username)}</text>
  <text x="1168" y="32" text-anchor="end" fill="#64748b" font-family="{FONT_MONO}" font-size="10.5">UPDATED {esc(gen_utc)} · SELF-HOSTED ACTIONS</text>
{"".join(chunks)}
</svg>
"""


def render_views_svg(
    traffic: dict[str, Any],
    repos: list[dict[str, Any]],
    gen_utc: str,
) -> str:
    status = traffic.get("status", "scope_fallback")
    daily = traffic.get("daily_totals") or {}
    total_stars = sum(int(r.get("stargazers_count") or 0) for r in repos)
    original_n = sum(1 for r in repos if not r.get("fork"))

    if status == "live":
        pill_text = f"LIVE TRAFFIC LEDGER · {traffic['repos_accessible']} PUBLIC REPOS"
        pill_color = "#10b981"
        m1_lbl, m1_val, m1_sub = "CUMULATIVE VIEWS", str(traffic["cumulative_views"]), f"since {traffic['tracking_started']}"
        m2_lbl, m2_val, m2_sub = "UNIQUE VISITORS", str(traffic["cumulative_uniques"]), "deduplicated daily buckets"
        m3_lbl, m3_val, m3_sub = "14-DAY WINDOW", str(traffic["window_14d_views"]), f"{traffic['window_14d_uniques']} uniques · rolling ledger"
    else:
        pill_text = "PUBLIC FOOTPRINT · ADD TRAFFIC_TOKEN FOR 14D VIEWS"
        pill_color = "#f59e0b"
        m1_lbl, m1_val, m1_sub = "TRACKED CATALOG", str(original_n), "original public repositories"
        m2_lbl, m2_val, m2_sub = "PUBLIC STARS", str(total_stars), "across visible repositories"
        m3_lbl, m3_val, m3_sub = "LEDGER STATUS", "READY", "stores 14d rolling history"

    # 14-day mini sparkline bars on right side
    days_sorted = sorted(daily.items())[-14:]
    max_v = max((v["count"] for _, v in days_sorted), default=0)
    bar_chunks = []
    bx0 = 844
    bw = 16
    bgap = 6
    base_y = 118
    max_h = 40
    for i in range(14):
        bx = bx0 + i * (bw + bgap)
        cnt = days_sorted[i][1]["count"] if i < len(days_sorted) else 0
        bh = max(4, int((cnt / max_v) * max_h)) if max_v > 0 else 4
        fill = "#10b981" if cnt > 0 else "#1e293b"
        bar_chunks.append(f'<rect x="{bx}" y="{base_y - bh}" width="{bw}" height="{bh}" rx="3" fill="{fill}"/>')

    cards = [
        (32, m1_lbl, m1_val, m1_sub, "#f59e0b"),
        (296, m2_lbl, m2_val, m2_sub, "#10b981"),
        (560, m3_lbl, m3_val, m3_sub, "#38bdf8"),
    ]
    card_svgs = []
    for cx, lbl, val, sub, acc in cards:
        card_svgs.append(
            f"""  <g transform="translate({cx}, 48)">
    <rect x="0" y="0" width="248" height="78" rx="10" fill="#131c27" stroke="#223042" stroke-width="1"/>
    <rect x="0" y="12" width="3" height="54" rx="1.5" fill="{acc}"/>
    <text x="16" y="23" fill="#94a3b8" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="1.0">{esc(lbl)}</text>
    <text x="16" y="51" fill="#f8fafc" font-family="{FONT_SANS}" font-size="24" font-weight="700">{esc(val)}</text>
    <text x="16" y="68" fill="#64748b" font-family="{FONT_MONO}" font-size="10">{esc(sub)}</text>
  </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="146" viewBox="0 0 1200 146" role="img" aria-label="Rolling repository views counter">
  <defs>
    <linearGradient id="bg-views" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0f151d"/>
      <stop offset="100%" stop-color="#0c1118"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="144" rx="14" fill="url(#bg-views)" stroke="#243244" stroke-width="1.2"/>
  <circle cx="38" cy="26" r="4.5" fill="{pill_color}"/>
  <text x="52" y="30" fill="#e2e8f0" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" letter-spacing="1.0">{esc(pill_text)}</text>
  <text x="1168" y="30" text-anchor="end" fill="#64748b" font-family="{FONT_MONO}" font-size="10">DATA/TRAFFIC.JSON · {esc(gen_utc)}</text>
{"".join(card_svgs)}
  <rect x="824" y="48" width="344" height="78" rx="10" fill="#131c27" stroke="#223042" stroke-width="1"/>
  <text x="844" y="64" fill="#94a3b8" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" letter-spacing="1.0">14-DAY TRAFFIC CADENCE</text>
  {"".join(bar_chunks)}
</svg>
"""


def _normalize_weeks(gql: dict[str, Any]) -> list[list[dict[str, Any]]]:
    raw_weeks = gql.get("weeks") or []
    weeks: list[list[dict[str, Any]]] = []
    for w in raw_weeks[-52:]:
        days = w.get("contributionDays") or []
        weeks.append(days)
    if not weeks:
        # Fallback empty 52-week calendar if GraphQL unavailable
        today = dt.date.today()
        start = today - dt.timedelta(days=52 * 7 - 1)
        for wi in range(52):
            row = []
            for di in range(7):
                d = start + dt.timedelta(days=wi * 7 + di)
                row.append({"date": d.isoformat(), "contributionCount": 0, "contributionLevel": "NONE"})
            weeks.append(row)
    return weeks


def _compute_streak_stats(weeks: list[list[dict[str, Any]]]) -> tuple[int, int, int]:
    total = 0
    active_days = 0
    longest = 0
    cur = 0
    for w in weeks:
        for d in w:
            cnt = int(d.get("contributionCount") or 0)
            total += cnt
            if cnt > 0:
                active_days += 1
                cur += 1
                if cur > longest:
                    longest = cur
            else:
                cur = 0
    return total, active_days, longest


def render_contrib_svg(gql: dict[str, Any], gen_utc: str) -> str:
    weeks = _normalize_weeks(gql)
    total, active_days, longest_streak = _compute_streak_stats(weeks)
    if gql.get("total_contributions"):
        total = int(gql["total_contributions"])

    grid_x = 64
    grid_y = 70
    cell = 16
    step = 21

    # Month labels
    month_labels = []
    seen_month = ""
    for wi, w in enumerate(weeks):
        if not w:
            continue
        date_str = str(w[0].get("date") or "")
        if len(date_str) >= 7:
            ym = date_str[:7]
            if ym != seen_month:
                seen_month = ym
                try:
                    m_abbr = dt.datetime.strptime(ym, "%Y-%m").strftime("%b").upper()
                except ValueError:
                    m_abbr = ym[5:7]
                mx = grid_x + wi * step
                if mx <= 1140:
                    month_labels.append(
                        f'<text x="{mx}" y="58" fill="#64748b" font-family="{FONT_MONO}" font-size="9.5">{esc(m_abbr)}</text>'
                    )

    # Cells
    cells = []
    for wi, w in enumerate(weeks):
        for di, d in enumerate(w[:7]):
            lvl = str(d.get("contributionLevel") or "NONE")
            cnt = int(d.get("contributionCount") or 0)
            color = HEAT_LEVELS.get(lvl, "#16202c")
            cx = grid_x + wi * step
            cy = grid_y + di * step
            stroke = ' stroke="#223143" stroke-width="0.7"' if lvl == "NONE" else ""
            cells.append(
                f'<rect x="{cx}" y="{cy}" width="{cell}" height="{cell}" rx="3.5" fill="{color}"{stroke}>'
                f'<title>{esc(str(d.get("date", "")))}: {cnt} contributions</title></rect>'
            )

    day_labels = [
        (1, "MON"),
        (3, "WED"),
        (5, "FRI"),
    ]
    day_svgs = [
        f'<text x="28" y="{grid_y + idx * step + 12}" fill="#64748b" font-family="{FONT_MONO}" font-size="9.5">{lbl}</text>'
        for idx, lbl in day_labels
    ]

    legend_colors = ["#16202c", "#14433a", "#107058", "#10b981", "#f59e0b"]
    legend_rects = "".join(
        f'<rect x="{1016 + i * 20}" y="226" width="14" height="14" rx="3" fill="{c}"/>'
        for i, c in enumerate(legend_colors)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="258" viewBox="0 0 1200 258" role="img" aria-label="52-week GitHub contribution heatmap">
  <defs>
    <linearGradient id="bg-contrib" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0f151d"/>
      <stop offset="100%" stop-color="#0c1118"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="256" rx="14" fill="url(#bg-contrib)" stroke="#243244" stroke-width="1.2"/>
  <circle cx="38" cy="28" r="4.5" fill="#10b981"/>
  <text x="52" y="32" fill="#e2e8f0" font-family="{FONT_MONO}" font-size="12" font-weight="600" letter-spacing="1.1">52-WEEK CONTRIBUTION HEATMAP</text>
  <text x="1168" y="32" text-anchor="end" fill="#94a3b8" font-family="{FONT_MONO}" font-size="11">{total} CONTRIBUTIONS · {active_days} ACTIVE DAYS · {longest_streak}D LONGEST STREAK</text>
  {"".join(month_labels)}
  {"".join(day_svgs)}
  {"".join(cells)}
  <text x="64" y="237" fill="#64748b" font-family="{FONT_MONO}" font-size="10">SOURCE: GITHUB GRAPHQL CONTRIBUTION CALENDAR · {esc(gen_utc)}</text>
  <text x="1008" y="237" text-anchor="end" fill="#64748b" font-family="{FONT_MONO}" font-size="10">LESS</text>
  {legend_rects}
  <text x="1122" y="237" fill="#64748b" font-family="{FONT_MONO}" font-size="10">MORE</text>
</svg>
"""


def render_snake_svg(gql: dict[str, Any]) -> str:
    """Pure CSS/SVG animated snake eating active contribution cells across the 52-week grid."""
    weeks = _normalize_weeks(gql)
    grid_x = 64
    grid_y = 60
    cell = 16
    step = 21

    # Build a serpentine traversal across all 52 columns so the snake visits every active cell smoothly
    active_coords: list[tuple[int, int, str]] = []
    bg_cells: list[str] = []
    for wi, w in enumerate(weeks):
        for di, d in enumerate(w[:7]):
            lvl = str(d.get("contributionLevel") or "NONE")
            cx = grid_x + wi * step
            cy = grid_y + di * step
            if lvl != "NONE":
                active_coords.append((wi, di, HEAT_LEVELS.get(lvl, "#10b981")))
            bg_cells.append(
                f'<rect x="{cx}" y="{cy}" width="{cell}" height="{cell}" rx="3.5" fill="#151f2b" stroke="#1d2a3a" stroke-width="0.6"/>'
            )

    # Order path: start left -> visit every active cell in serpentine column order -> exit right
    ordered_active = sorted(
        active_coords,
        key=lambda t: (t[0], t[1] if t[0] % 2 == 0 else -t[1]),
    )

    waypoints: list[tuple[int, int]] = [(0, 3)]
    for wi, di, _ in ordered_active:
        prev_w, prev_d = waypoints[-1]
        # Add orthogonal corner elbow so snake moves strictly on grid lines!
        if prev_w != wi and prev_d != di:
            waypoints.append((wi, prev_d))
        waypoints.append((wi, di))
    if len(waypoints) < 8:
        # Ensure lively serpentine sweep even on quiet calendars
        for wi in (6, 14, 22, 30, 38, 46, 51):
            row = 1 if (wi // 8) % 2 == 0 else 5
            prev_w, prev_d = waypoints[-1]
            if prev_w != wi:
                waypoints.append((wi, prev_d))
            waypoints.append((wi, row))
    else:
        last_w, last_d = waypoints[-1]
        if last_w < 51:
            waypoints.append((51, last_d))

    # Deduplicate consecutive identical waypoints
    clean_pts: list[tuple[int, int]] = []
    for pt in waypoints:
        if not clean_pts or clean_pts[-1] != pt:
            clean_pts.append(pt)

    # Compute cumulative Manhattan distance for constant speed animation
    cum_dist = [0.0]
    for i in range(1, len(clean_pts)):
        dx = abs(clean_pts[i][0] - clean_pts[i - 1][0])
        dy = abs(clean_pts[i][1] - clean_pts[i - 1][1])
        cum_dist.append(cum_dist[-1] + max(1, dx + dy))
    total_dist = cum_dist[-1] or 1.0

    # Map each active cell to its exact eat time fraction
    eat_fraction: dict[tuple[int, int], float] = {}
    for idx, pt in enumerate(clean_pts):
        if pt not in eat_fraction:
            eat_fraction[pt] = cum_dist[idx] / total_dist

    dur = 18.0
    css_lines: list[str] = []

    # Active cells fade smoothly to eaten state when the snake head arrives
    active_rects: list[str] = []
    for idx, (wi, di, color) in enumerate(ordered_active):
        cx = grid_x + wi * step
        cy = grid_y + di * step
        frac = eat_fraction.get((wi, di), 0.5)
        p_before = max(0.0, round(frac * 100.0 - 0.8, 2))
        p_eat = min(98.5, round(frac * 100.0 + 0.4, 2))
        cname = f"c{idx}"
        css_lines.append(
            f"@keyframes e{idx} {{ 0%, {p_before}% {{ opacity: 1; }} {p_eat}%, 96% {{ opacity: 0.14; }} 100% {{ opacity: 1; }} }}"
            f" .{cname} {{ animation: e{idx} {dur:.1f}s linear infinite; }}"
        )
        active_rects.append(
            f'<rect class="{cname}" x="{cx}" y="{cy}" width="{cell}" height="{cell}" rx="3.5" fill="{color}"/>'
        )

    # Build shared @keyframes for snake head + 5 trailing body segments
    kf_stops: list[str] = []
    for idx, (wi, di) in enumerate(clean_pts):
        pct = round((cum_dist[idx] / total_dist) * 100.0, 2)
        px = grid_x + wi * step
        py = grid_y + di * step
        kf_stops.append(f"{pct}% {{ transform: translate({px}px, {py}px); }}")
    css_lines.append(f"@keyframes snake-run {{ {' '.join(kf_stops)} }}")

    snake_segments = [
        ("s0", "#fbbf24", 16, 0.0, 1.0),
        ("s1", "#f59e0b", 15, -0.14, 0.95),
        ("s2", "#10b981", 14, -0.28, 0.9),
        ("s3", "#10b981", 13, -0.42, 0.8),
        ("s4", "#059669", 12, -0.56, 0.68),
        ("s5", "#047857", 10, -0.70, 0.55),
    ]
    seg_elems = []
    for cls, fill, sz, delay, op in snake_segments:
        off = (cell - sz) / 2.0
        css_lines.append(
            f".{cls} {{ animation: snake-run {dur:.1f}s linear {delay:.2f}s infinite; }}"
        )
        seg_elems.append(
            f'<g class="{cls}"><rect x="{off:.1f}" y="{off:.1f}" width="{sz}" height="{sz}" rx="4" fill="{fill}" opacity="{op}"/></g>'
        )

    # Also draw a subtle path trace line behind the snake
    path_d = " ".join(
        f"{'M' if i == 0 else 'L'} {grid_x + wi * step + cell / 2:.1f} {grid_y + di * step + cell / 2:.1f}"
        for i, (wi, di) in enumerate(clean_pts)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="232" viewBox="0 0 1200 232" role="img" aria-label="Animated GitHub contribution snake">
  <defs>
    <linearGradient id="bg-snake" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0f151d"/>
      <stop offset="100%" stop-color="#0c1118"/>
    </linearGradient>
  </defs>
  <style>
    {" ".join(css_lines)}
  </style>
  <rect x="1" y="1" width="1198" height="230" rx="14" fill="url(#bg-snake)" stroke="#243244" stroke-width="1.2"/>
  <circle cx="38" cy="28" r="4.5" fill="#f59e0b"/>
  <text x="52" y="32" fill="#e2e8f0" font-family="{FONT_MONO}" font-size="12" font-weight="600" letter-spacing="1.1">CONTRIBUTION SNAKE · LIVE GRID TRAVERSAL</text>
  <text x="1168" y="32" text-anchor="end" fill="#64748b" font-family="{FONT_MONO}" font-size="10.5">{len(ordered_active)} ACTIVE CELLS CONSUMED · PURE SVG/CSS ANIMATION</text>
  {"".join(bg_cells)}
  <path d="{path_d}" fill="none" stroke="#1e2d3d" stroke-width="1.5" stroke-dasharray="3 4"/>
  {"".join(active_rects)}
  {"".join(reversed(seg_elems))}
</svg>
"""


def render_langs_svg(
    langs: list[dict[str, Any]],
    scanned_repos: int,
    total_bytes: int,
) -> str:
    bar_x = 32
    bar_y = 62
    bar_w = 1136
    bar_h = 16

    segs = []
    cursor = float(bar_x)
    total_pct = sum(float(x["pct"]) for x in langs) or 100.0
    for i, item in enumerate(langs):
        seg_w = (float(item["pct"]) / total_pct) * bar_w
        if i == len(langs) - 1:
            seg_w = max(2.0, (bar_x + bar_w) - cursor)
        segs.append(f'    <rect x="{cursor:.1f}" y="{bar_y}" width="{seg_w:.1f}" height="{bar_h}" fill="{item["color"]}"/>')
        cursor += seg_w

    col_w = 272
    gap_x = 16
    row_h = 64
    gap_y = 14
    start_y = 98
    cards = []
    for idx, item in enumerate(langs[:8]):
        col = idx % 4
        row = idx // 4
        lx = bar_x + col * (col_w + gap_x)
        ly = start_y + row * (row_h + gap_y)
        mini_w = max(6.0, min(240.0, (float(item["pct"]) / 100.0) * 240.0))
        cards.append(
            f"""  <g transform="translate({lx}, {ly})">
    <rect x="0" y="0" width="{col_w}" height="{row_h}" rx="9" fill="#131c27" stroke="#223042" stroke-width="1"/>
    <circle cx="18" cy="22" r="5" fill="{item['color']}"/>
    <text x="31" y="26" fill="#f1f5f9" font-family="{FONT_SANS}" font-size="14" font-weight="600">{esc(item['name'])}</text>
    <text x="{col_w - 14}" y="26" text-anchor="end" fill="#e2e8f0" font-family="{FONT_MONO}" font-size="13" font-weight="700">{item['pct']:.1f}%</text>
    <rect x="16" y="40" width="240" height="5" rx="2.5" fill="#1e293b"/>
    <rect x="16" y="40" width="{mini_w:.1f}" height="5" rx="2.5" fill="{item['color']}"/>
    <text x="{col_w - 14}" y="57" text-anchor="end" fill="#64748b" font-family="{FONT_MONO}" font-size="9.5">{esc(fmt_bytes(int(item['bytes'])))}</text>
  </g>"""
        )

    rows_needed = 1 if len(langs) <= 4 else 2
    total_h = start_y + rows_needed * row_h + (rows_needed - 1) * gap_y + 24
    sub_right = f"{scanned_repos} ORIGINAL PUBLIC REPOS · {fmt_bytes(total_bytes)} INDEXED"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{total_h}" viewBox="0 0 1200 {total_h}" role="img" aria-label="Most used programming languages">
  <defs>
    <linearGradient id="bg-langs" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0f151d"/>
      <stop offset="100%" stop-color="#0c1118"/>
    </linearGradient>
    <clipPath id="lang-bar-clip">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="8"/>
    </clipPath>
  </defs>
  <rect x="1" y="1" width="1198" height="{total_h - 2}" rx="14" fill="url(#bg-langs)" stroke="#243244" stroke-width="1.2"/>
  <circle cx="38" cy="30" r="4.5" fill="#f59e0b"/>
  <text x="52" y="34" fill="#e2e8f0" font-family="{FONT_MONO}" font-size="12" font-weight="600" letter-spacing="1.1">LANGUAGE FOOTPRINT · ORIGINAL PUBLIC CODE</text>
  <text x="1168" y="34" text-anchor="end" fill="#64748b" font-family="{FONT_MONO}" font-size="10.5">{esc(sub_right)}</text>
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="8" fill="#1e293b"/>
  <g clip-path="url(#lang-bar-clip)">
{"".join(segs)}
  </g>
{"".join(cards)}
</svg>
"""


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    out_dir = repo_root / "assets" / "generated"
    out_dir.mkdir(parents=True, exist_ok=True)
    traffic_file = repo_root / "data" / "traffic.json"

    token = resolve_token()
    gen_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    user, repos = fetch_public_repos(USERNAME, token)
    gql = fetch_graphql_contributions(USERNAME, token)
    langs, scanned_repos, total_bytes = fetch_language_breakdown(repos, USERNAME, token)
    traffic = update_rolling_traffic(traffic_file, USERNAME, repos, token)

    (out_dir / "stats.svg").write_text(render_stats_svg(USERNAME, repos, gql, user, gen_utc), encoding="utf-8")
    (out_dir / "views.svg").write_text(render_views_svg(traffic, repos, gen_utc), encoding="utf-8")
    (out_dir / "contrib.svg").write_text(render_contrib_svg(gql, gen_utc), encoding="utf-8")
    (out_dir / "snake.svg").write_text(render_snake_svg(gql), encoding="utf-8")
    (out_dir / "langs.svg").write_text(render_langs_svg(langs, scanned_repos, total_bytes), encoding="utf-8")

    summary = {
        "username": USERNAME,
        "generated_utc": gen_utc,
        "public_repos": len(repos),
        "total_stars": sum(int(r.get("stargazers_count") or 0) for r in repos),
        "commits_12m": gql.get("commits"),
        "total_contributions_12m": gql.get("total_contributions"),
        "followers": int(user.get("followers") or 0),
        "traffic_status": traffic["status"],
        "traffic_repos_accessible": traffic["repos_accessible"],
        "cumulative_views": traffic["cumulative_views"],
        "lang_repos_scanned": scanned_repos,
        "top_languages": [(x["name"], x["pct"]) for x in langs],
    }
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
