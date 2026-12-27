"""Self-contained, zero-CDN interactive X-Ray Token Optimizer & Animated Architecture Studio."""

from __future__ import annotations

import html
import json
from typing import Any


def render_html(report: dict[str, Any]) -> str:
    """Render an editorial, animated Token Optimizer & Architecture Studio (Dark + Light themes)."""
    title = html.escape(str(report.get("repo_name", "Repository")))
    data_json = json.dumps(report, ensure_ascii=False).replace("</", "<\\/")

    return f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title} — RepoXRay Studio</title>
<style>
  :root, [data-theme="dark"] {{
    --bg: #0b0d10;
    --bg-grid: rgba(255, 255, 255, 0.032);
    --surface: #12151a;
    --surface-2: #191d24;
    --border: #252a34;
    --border-strong: #38404f;
    --text: #f3f2ee;
    --text-2: #a3aab6;
    --text-3: #6c7380;
    --accent: #e85d2a;
    --accent-soft: rgba(232, 93, 42, 0.14);
    --ok: #22c55e;
    --ok-soft: rgba(34, 197, 94, 0.14);
    --warn: #eab308;
    --danger: #ef4444;
    --shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
    --mono: ui-monospace, SFMono-Regular, "Cascadia Code", Consolas, monospace;
    --sans: "Segoe UI", Inter, -apple-system, BlinkMacSystemFont, sans-serif;
  }}
  [data-theme="light"] {{
    --bg: #f5f2eb;
    --bg-grid: rgba(20, 20, 19, 0.045);
    --surface: #ffffff;
    --surface-2: #efece4;
    --border: #ddd7ca;
    --border-strong: #bfb7a7;
    --text: #141413;
    --text-2: #4e4b45;
    --text-3: #837e73;
    --accent: #d94e1f;
    --accent-soft: rgba(217, 78, 31, 0.11);
    --ok: #15803d;
    --ok-soft: rgba(21, 128, 61, 0.12);
    --warn: #b45309;
    --danger: #dc2626;
    --shadow: 0 8px 24px rgba(20, 20, 19, 0.06);
  }}
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0;
    padding: 0;
    background: var(--bg);
    color: var(--text);
    font-family: var(--sans);
    font-size: 13px;
    line-height: 1.5;
    -webkit-font-smoothing: antialiased;
    transition: background .25s ease, color .25s ease;
  }}
  body {{
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    background-image:
      linear-gradient(var(--bg-grid) 1px, transparent 1px),
      linear-gradient(90deg, var(--bg-grid) 1px, transparent 1px);
    background-size: 28px 28px;
  }}

  /* Opening X-Ray Optical Scan Sweep */
  .scan-beam {{
    position: fixed;
    left: 0;
    right: 0;
    top: -4px;
    height: 3px;
    background: linear-gradient(90deg, transparent, var(--accent), transparent);
    box-shadow: 0 0 18px var(--accent);
    z-index: 999;
    pointer-events: none;
    animation: xraySweep 1.15s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  }}
  @keyframes xraySweep {{
    0% {{ transform: translateY(0); opacity: 0.95; }}
    85% {{ opacity: 0.7; }}
    100% {{ transform: translateY(100vh); opacity: 0; }}
  }}
  @keyframes riseIn {{
    from {{ opacity: 0; transform: translateY(10px); }}
    to {{ opacity: 1; transform: translateY(0); }}
  }}
  .stagger {{ animation: riseIn .45s cubic-bezier(0.16, 1, 0.3, 1) both; }}
  .stagger:nth-child(2) {{ animation-delay: .05s; }}
  .stagger:nth-child(3) {{ animation-delay: .10s; }}
  .stagger:nth-child(4) {{ animation-delay: .15s; }}

  /* Header */
  header {{
    position: sticky;
    top: 0;
    z-index: 30;
    background: color-mix(in srgb, var(--surface) 88%, transparent);
    backdrop-filter: blur(12px);
    border-bottom: 1px solid var(--border);
    padding: 0 22px;
    height: 58px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 14px;
  }}
  .brand {{
    display: flex;
    align-items: center;
    gap: 10px;
    font-weight: 700;
    letter-spacing: -0.02em;
  }}
  .brand-box {{
    width: 28px;
    height: 28px;
    border-radius: 7px;
    background: var(--accent);
    color: #fff;
    display: grid;
    place-items: center;
    font-family: var(--mono);
    font-size: 12px;
    font-weight: 800;
    position: relative;
    overflow: hidden;
  }}
  .brand-box::after {{
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(120deg, transparent 30%, rgba(255,255,255,0.35) 50%, transparent 70%);
    transform: translateX(-100%);
    animation: sheen 4s ease-in-out infinite;
  }}
  @keyframes sheen {{
    0%, 70% {{ transform: translateX(-120%); }}
    100% {{ transform: translateX(120%); }}
  }}
  .live-dot {{
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--ok);
    animation: pulseDot 2.2s ease-in-out infinite;
  }}
  @keyframes pulseDot {{
    0%, 100% {{ opacity: 1; transform: scale(1); }}
    50% {{ opacity: 0.45; transform: scale(0.8); }}
  }}

  .nav-pills {{
    display: flex;
    gap: 4px;
    background: var(--bg);
    border: 1px solid var(--border);
    padding: 4px;
    border-radius: 9px;
  }}
  .nav-btn {{
    border: none;
    background: transparent;
    color: var(--text-2);
    padding: 6px 14px;
    border-radius: 6px;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    transition: all .18s ease;
  }}
  .nav-btn:hover {{ color: var(--text); }}
  .nav-btn.active {{
    background: var(--surface);
    color: var(--text);
    box-shadow: 0 1px 3px rgba(0,0,0,0.2), inset 0 0 0 1px var(--border);
  }}

  .head-right {{ display: flex; align-items: center; gap: 8px; }}
  select, input[type="search"] {{
    background: var(--bg);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 7px;
    padding: 6px 10px;
    font-size: 12px;
    outline: none;
    transition: border-color .15s;
  }}
  select:focus, input[type="search"]:focus {{ border-color: var(--accent); }}
  .btn {{
    background: var(--surface);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 7px;
    padding: 6px 12px;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    transition: transform .12s ease, border-color .15s, background .15s;
  }}
  .btn:hover {{ border-color: var(--border-strong); background: var(--surface-2); }}
  .btn:active {{ transform: scale(0.97); }}
  .btn-primary {{
    background: var(--accent);
    color: #fff;
    border-color: var(--accent);
  }}
  .btn-primary:hover {{ filter: brightness(1.08); background: var(--accent); border-color: var(--accent); }}

  /* Views */
  .view {{ display: none; flex: 1; }}
  .view.active {{ display: block; }}
  .wrap {{ max-width: 1360px; margin: 0 auto; padding: 22px; }}

  /* Hero Bento Top */
  .hero-bento {{
    display: grid;
    grid-template-columns: 310px 1fr;
    gap: 16px;
    margin-bottom: 18px;
  }}
  @media (max-width: 960px) {{ .hero-bento {{ grid-template-columns: 1fr; }} }}

  .card {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    box-shadow: var(--shadow);
    overflow: hidden;
  }}
  .card-head {{
    padding: 13px 16px;
    border-bottom: 1px solid var(--border);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
  }}
  .card-title {{
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--text-2);
  }}
  .card-body {{ padding: 16px; }}

  /* Animated SVG Ring Gauge */
  .gauge-card {{
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 18px;
    text-align: center;
  }}
  .ring-wrap {{ position: relative; width: 148px; height: 148px; }}
  .ring-wrap svg {{ width: 100%; height: 100%; transform: rotate(-90deg); }}
  .ring-track {{ fill: none; stroke: var(--surface-2); stroke-width: 11; }}
  .ring-fill {{
    fill: none;
    stroke: var(--accent);
    stroke-width: 11;
    stroke-linecap: round;
    transition: stroke-dashoffset .55s cubic-bezier(0.22, 1, 0.36, 1), stroke .3s ease;
  }}
  .ring-center {{
    position: absolute;
    inset: 0;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
  }}
  .ring-pct {{ font-family: var(--mono); font-size: 26px; font-weight: 800; letter-spacing: -0.04em; }}
  .ring-sub {{ font-size: 11px; color: var(--text-3); }}

  /* Metrics Grid */
  .metrics-4 {{
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 12px;
    margin-bottom: 14px;
  }}
  @media (max-width: 720px) {{ .metrics-4 {{ grid-template-columns: repeat(2, 1fr); }} }}
  .metric-tile {{
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 9px;
    padding: 13px 14px;
    transition: border-color .2s, transform .2s;
  }}
  .metric-tile:hover {{ border-color: var(--border-strong); transform: translateY(-2px); }}
  .m-label {{ font-size: 11px; color: var(--text-3); text-transform: uppercase; letter-spacing: 0.05em; }}
  .m-val {{ font-family: var(--mono); font-size: 21px; font-weight: 700; margin-top: 5px; letter-spacing: -0.03em; }}
  .m-sub {{ font-size: 11px; color: var(--text-2); margin-top: 2px; }}

  /* Optimizer Advisor Cards */
  .opt-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 12px;
  }}
  .opt-card {{
    background: var(--bg);
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent);
    border-radius: 9px;
    padding: 13px 14px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 10px;
    transition: transform .18s ease, border-color .18s ease;
  }}
  .opt-card:hover {{ transform: translateY(-2px); border-color: var(--border-strong); border-left-color: var(--accent); }}
  .opt-card.tip {{ border-left-color: var(--ok); }}
  .opt-badge {{
    display: inline-flex;
    align-items: center;
    gap: 5px;
    font-family: var(--mono);
    font-size: 11px;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 99px;
    background: var(--ok-soft);
    color: var(--ok);
  }}
  .opt-title {{ font-weight: 700; font-size: 13px; margin-top: 4px; }}
  .opt-desc {{ font-size: 12px; color: var(--text-2); }}

  /* Main 2-Col Section */
  .main-grid {{
    display: grid;
    grid-template-columns: 1fr 360px;
    gap: 16px;
    align-items: start;
  }}
  @media (max-width: 1040px) {{ .main-grid {{ grid-template-columns: 1fr; }} }}

  /* Table */
  .table-wrap {{ overflow-x: auto; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 12px; }}
  th {{
    text-align: left;
    font-size: 10.5px;
    font-weight: 700;
    color: var(--text-3);
    text-transform: uppercase;
    letter-spacing: 0.06em;
    padding: 10px 12px;
    border-bottom: 1px solid var(--border);
    cursor: pointer;
    user-select: none;
  }}
  th:hover {{ color: var(--text); }}
  td {{
    padding: 9px 12px;
    border-bottom: 1px solid color-mix(in srgb, var(--border) 60%, transparent);
    transition: background .12s;
  }}
  tr:hover td {{ background: var(--surface-2); }}
  tr.excluded td {{ opacity: 0.36; text-decoration: line-through; }}
  .num {{ text-align: right; font-family: var(--mono); white-space: nowrap; }}
  .mono {{ font-family: var(--mono); }}
  .tag {{
    font-family: var(--mono);
    font-size: 10.5px;
    padding: 2px 7px;
    border-radius: 5px;
    background: var(--surface-2);
    color: var(--text-2);
  }}
  .tag.entry {{ background: var(--ok-soft); color: var(--ok); }}
  .bar-bg {{ width: 88px; height: 6px; border-radius: 99px; background: var(--surface-2); overflow: hidden; }}
  .bar-fg {{ height: 100%; background: var(--accent); border-radius: 99px; transition: width .35s ease; }}

  /* Ignore Box */
  pre.ignore-box {{
    margin: 0;
    padding: 11px 12px;
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 8px;
    font-family: var(--mono);
    font-size: 11.5px;
    color: var(--text-2);
    max-height: 150px;
    overflow: auto;
    white-space: pre-wrap;
  }}

  /* Graph View */
  .graph-shell {{
    display: grid;
    grid-template-columns: 1fr 350px;
    height: calc(100vh - 58px);
  }}
  @media (max-width: 960px) {{
    .graph-shell {{ grid-template-columns: 1fr; height: auto; }}
    .graph-stage {{ height: 520px; }}
  }}
  .graph-stage {{ position: relative; overflow: hidden; }}
  canvas {{ width: 100%; height: 100%; display: block; cursor: grab; }}
  canvas:active {{ cursor: grabbing; }}
  .graph-bar {{
    position: absolute;
    left: 16px;
    top: 16px;
    display: flex;
    gap: 8px;
  }}
  .graph-note {{
    position: absolute;
    left: 16px;
    bottom: 16px;
    background: color-mix(in srgb, var(--surface) 90%, transparent);
    border: 1px solid var(--border);
    padding: 5px 10px;
    border-radius: 7px;
    font-size: 11px;
    color: var(--text-2);
  }}
  .inspector {{
    background: var(--surface);
    border-left: 1px solid var(--border);
    padding: 18px;
    overflow-y: auto;
  }}
  .chips {{ display: flex; flex-wrap: wrap; gap: 6px; margin-top: 6px; }}
  .chip {{
    font-family: var(--mono);
    font-size: 11px;
    padding: 3px 8px;
    border-radius: 6px;
    background: var(--bg);
    border: 1px solid var(--border);
    color: var(--text-2);
  }}

  /* LLM Map */
  textarea.map-box {{
    width: 100%;
    min-height: 64vh;
    background: var(--bg);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 9px;
    padding: 16px;
    font-family: var(--mono);
    font-size: 12px;
    line-height: 1.6;
    resize: vertical;
  }}
</style>
</head>
<body>
<div class="scan-beam"></div>

<header>
  <div class="brand">
    <span class="brand-box">XR</span>
    <span>RepoXRay</span>
    <span style="color:var(--border-strong)">/</span>
    <span class="mono" style="font-size:13px">{title}</span>
    <span class="live-dot" title="Offline Interactive Analysis Active"></span>
  </div>

  <div class="nav-pills" role="tablist">
    <button class="nav-btn active" data-tab="audit">Token Optimizer</button>
    <button class="nav-btn" data-tab="graph">Live Flow Graph</button>
    <button class="nav-btn" data-tab="map">Compressed LLM Map</button>
  </div>

  <div class="head-right">
    <select id="modelSelect" title="LLM Context &amp; Pricing Model">
      <option value="200000|3.0">Claude Sonnet · 200K ($3/1M)</option>
      <option value="200000|15.0">Claude Opus · 200K ($15/1M)</option>
      <option value="128000|2.5">GPT-4o · 128K ($2.5/1M)</option>
      <option value="1000000|1.25">Gemini Pro · 1M ($1.25/1M)</option>
    </select>
    <button class="btn" id="themeBtn" title="Toggle Light / Dark Editorial Theme">Light Mode</button>
    <button class="btn btn-primary" id="copyMapTop">Copy LLM Map</button>
  </div>
</header>

<!-- TAB 1: TOKEN OPTIMIZER STUDIO -->
<section class="view active" id="view-audit">
  <div class="wrap">
    <div class="hero-bento stagger">
      <div class="card gauge-card">
        <div class="ring-wrap">
          <svg viewBox="0 0 120 120">
            <circle class="ring-track" cx="60" cy="60" r="50" />
            <circle class="ring-fill" id="ringFill" cx="60" cy="60" r="50" stroke-dasharray="314.16" stroke-dashoffset="314.16" />
          </svg>
          <div class="ring-center">
            <span class="ring-pct" id="ringPct">0%</span>
            <span class="ring-sub" id="ringLimit">of 200K</span>
          </div>
        </div>
        <div style="margin-top:12px;font-weight:700;font-size:13px" id="ringHeadline">Context Window Load</div>
        <div style="font-size:11.5px;color:var(--text-2);margin-top:3px" id="ringCostNote"></div>
      </div>

      <div class="card">
        <div class="card-head">
          <span class="card-title">Smart Token Reduction Advisor</span>
          <button class="btn" id="applyAllTipsBtn">Simulate All Savings</button>
        </div>
        <div class="card-body">
          <div class="metrics-4" id="metricsStrip"></div>
          <div class="opt-grid" id="advisorGrid"></div>
        </div>
      </div>
    </div>

    <div class="main-grid stagger">
      <div class="card">
        <div class="card-head">
          <span class="card-title">File Token Consumption <span class="mono" style="color:var(--accent);margin-left:6px" id="excludedBadge"></span></span>
          <div style="display:flex;gap:8px;align-items:center">
            <input id="tableFilter" type="search" placeholder="Filter path or language..." />
            <button class="btn" id="resetExBtn">Reset</button>
          </div>
        </div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th style="width:36px">Use</th>
                <th data-sort="id">File Path</th>
                <th data-sort="language">Lang</th>
                <th data-sort="lines" class="num">Lines</th>
                <th data-sort="tokens" class="num">Tokens</th>
                <th data-sort="token_share" class="num">Share</th>
                <th>Impact</th>
                <th data-sort="in_degree" class="num">Deps</th>
              </tr>
            </thead>
            <tbody id="fileTableBody"></tbody>
          </table>
        </div>
      </div>

      <div style="display:flex;flex-direction:column;gap:16px">
        <div class="card">
          <div class="card-head">
            <span class="card-title">Auto .claudeignore / .cursorignore</span>
            <button class="btn btn-primary" id="copyIgnoreBtn">Copy Ignore</button>
          </div>
          <div class="card-body">
            <div style="font-size:11.5px;color:var(--text-2);margin-bottom:8px">
              Uncheck heavy files in the table or click <b>Simulate</b> on any tip — your ready-to-use ignore file updates live:
            </div>
            <pre class="ignore-box" id="ignorePreview"></pre>
          </div>
        </div>

        <div class="card">
          <div class="card-head">
            <span class="card-title">Recommended Reading Order</span>
          </div>
          <div class="card-body" id="readingList" style="display:flex;flex-direction:column;gap:8px"></div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- TAB 2: ANIMATED FLOW GRAPH -->
<section class="view" id="view-graph">
  <div class="graph-shell">
    <div class="graph-stage">
      <canvas id="graphCanvas"></canvas>
      <div class="graph-bar">
        <input id="graphSearch" type="search" placeholder="Search module, class, function..." />
        <button class="btn" id="resetCamBtn">Reset Camera</button>
      </div>
      <div class="graph-note">Live dependency pulses · Hover to highlight neighbors · Drag &amp; scroll to zoom</div>
    </div>
    <aside class="inspector" id="inspectorPanel">
      <div class="card-title" style="margin-bottom:8px">Module Inspector</div>
      <div style="color:var(--text-2)">Click any module card to inspect incoming/outgoing imports, symbols, and token footprint.</div>
    </aside>
  </div>
</section>

<!-- TAB 3: COMPRESSED LLM MAP -->
<section class="view" id="view-map">
  <div class="wrap">
    <div class="card">
      <div class="card-head">
        <span class="card-title">Compressed AI Context Map <span class="mono" style="color:var(--ok);margin-left:8px" id="mapBadge"></span></span>
        <div style="display:flex;gap:8px">
          <button class="btn" id="downloadMapBtn">Download .md</button>
          <button class="btn btn-primary" id="copyMapBtn">Copy Map</button>
        </div>
      </div>
      <div class="card-body">
        <textarea id="llmMapText" class="map-box" readonly></textarea>
      </div>
    </div>
  </div>
</section>

<script>
const REPORT = {data_json};
const CIRC = 2 * Math.PI * 50;
function fmt(n) {{ return Number(n || 0).toLocaleString("en-US"); }}

// Theme switcher
const themeBtn = document.getElementById("themeBtn");
themeBtn.addEventListener("click", () => {{
  const root = document.documentElement;
  const next = root.dataset.theme === "dark" ? "light" : "dark";
  root.dataset.theme = next;
  themeBtn.textContent = next === "dark" ? "Light Mode" : "Dark Mode";
}});

// Tabs
document.querySelectorAll(".nav-btn").forEach(btn => {{
  btn.addEventListener("click", () => {{
    document.querySelectorAll(".nav-btn").forEach(b => b.classList.remove("active"));
    document.querySelectorAll(".view").forEach(v => v.classList.remove("active"));
    btn.classList.add("active");
    document.getElementById("view-" + btn.dataset.tab).classList.add("active");
    if (btn.dataset.tab === "graph") resizeCanvas();
  }});
}});

// Smooth count-up helper
function animateValue(el, to, prefix = "", suffix = "", decimals = 0) {{
  const start = performance.now();
  const dur = 650;
  function tick(now) {{
    const t = Math.min(1, (now - start) / dur);
    const eased = 1 - Math.pow(1 - t, 3);
    const val = to * eased;
    el.textContent = prefix + (decimals ? val.toFixed(decimals) : fmt(Math.round(val))) + suffix;
    if (t < 1) requestAnimationFrame(tick);
  }}
  requestAnimationFrame(tick);
}}

const excluded = new Set();
let sortKey = "tokens";
let sortDir = -1;
let tableQuery = "";
let firstRender = true;

function getModel() {{
  const [limit, price] = document.getElementById("modelSelect").value.split("|").map(Number);
  return {{ limit, price }};
}}

function updateIgnoreBox() {{
  const items = new Set([...(REPORT.suggested_ignore || []), ...excluded]);
  const lines = [
    "# Auto-generated by RepoXRay — drop into .claudeignore or .cursorignore",
    "node_modules/",
    "dist/",
    "build/",
    "*.lock",
    ...[...items].sort(),
  ];
  document.getElementById("ignorePreview").textContent = lines.join("\\n");
}}

function renderDashboard() {{
  const s = REPORT.summary;
  const activeNodes = REPORT.nodes.filter(n => !excluded.has(n.id));
  const activeTokens = activeNodes.reduce((a, b) => a + b.tokens, 0);
  const savedTok = s.total_tokens - activeTokens;
  const {{ limit, price }} = getModel();

  const pct = Math.min(100, (activeTokens / limit) * 100);
  const costOnce = (activeTokens / 1_000_000) * price;
  const cost50 = costOnce * 50;
  const mapCost50 = ((s.llm_map_tokens / 1_000_000) * price) * 50;

  // Ring gauge
  const ring = document.getElementById("ringFill");
  ring.style.strokeDashoffset = String(CIRC * (1 - Math.max(0.015, pct / 100)));
  ring.style.stroke = pct > 75 ? "var(--danger)" : pct < 25 ? "var(--ok)" : "var(--accent)";
  document.getElementById("ringPct").textContent = `${{pct.toFixed(1)}}%`;
  document.getElementById("ringLimit").textContent = `of ${{fmt(limit)}}`;
  document.getElementById("ringHeadline").textContent =
    savedTok > 0 ? `Saved ~${{fmt(savedTok)}} tokens` : "Full Context Window Load";
  document.getElementById("ringCostNote").textContent =
    `1 load: $${{costOnce.toFixed(4)}} · 50-turn chat: $${{cost50.toFixed(2)}} (LLM Map: $${{mapCost50.toFixed(3)}})`;

  // Metrics strip
  document.getElementById("metricsStrip").innerHTML = `
    <div class="metric-tile">
      <div class="m-label">Active Context</div>
      <div class="m-val" id="mvTok" style="color:var(--accent)">${{fmt(activeTokens)}}</div>
      <div class="m-sub">${{activeNodes.length}} / ${{s.total_files}} files</div>
    </div>
    <div class="metric-tile">
      <div class="m-label">LLM Map Size</div>
      <div class="m-val" id="mvMap" style="color:var(--ok)">${{fmt(s.llm_map_tokens)}}</div>
      <div class="m-sub">-${{s.compression_pct}}% token reduction</div>
    </div>
    <div class="metric-tile">
      <div class="m-label">50-Turn Cost</div>
      <div class="m-val" id="mvCost">$${{cost50.toFixed(2)}}</div>
      <div class="m-sub">Map only: $${{mapCost50.toFixed(3)}}</div>
    </div>
    <div class="metric-tile">
      <div class="m-label">Codebase Scale</div>
      <div class="m-val" id="mvLines">${{fmt(s.total_lines)}}</div>
      <div class="m-sub">${{s.total_edges}} internal edges</div>
    </div>
  `;
  if (firstRender) {{
    firstRender = false;
    animateValue(document.getElementById("mvTok"), activeTokens);
    animateValue(document.getElementById("mvMap"), s.llm_map_tokens);
    animateValue(document.getElementById("mvCost"), cost50, "$", "", 2);
    animateValue(document.getElementById("mvLines"), s.total_lines);
  }}

  document.getElementById("excludedBadge").textContent =
    excluded.size > 0 ? `(${{excluded.size}} excluded · -${{fmt(savedTok)}} tok)` : "";
  updateIgnoreBox();
}}

// Advisor cards
function renderAdvisor() {{
  const recs = REPORT.recommendations || [];
  document.getElementById("advisorGrid").innerHTML = recs.map((r, i) => `
    <div class="opt-card ${{r.severity === "tip" ? "tip" : ""}}">
      <div>
        <span class="opt-badge">Save ~${{fmt(r.saving_tokens)}} tok (-${{r.saving_pct}}%)</span>
        <div class="opt-title">${{r.title}}</div>
        <div class="opt-desc">${{r.detail}}</div>
      </div>
      ${{r.targets && r.targets.length
        ? `<button class="btn" data-rec-idx="${{i}}">Simulate Exclusion (${{r.targets.length}} file${{r.targets.length > 1 ? "s" : ""}})</button>`
        : `<button class="btn btn-primary" data-jump-map="1">Open Compressed LLM Map</button>`
      }}
    </div>
  `).join("");
}}

document.getElementById("advisorGrid").addEventListener("click", (e) => {{
  const sim = e.target.closest("[data-rec-idx]");
  if (sim) {{
    const rec = (REPORT.recommendations || [])[Number(sim.dataset.recIdx)];
    if (rec && rec.targets) {{
      rec.targets.forEach(t => excluded.add(t));
      renderDashboard();
      renderTable();
    }}
    return;
  }}
  if (e.target.closest("[data-jump-map]")) {{
    document.querySelector('.nav-btn[data-tab="map"]').click();
  }}
}});

document.getElementById("applyAllTipsBtn").addEventListener("click", () => {{
  (REPORT.recommendations || []).forEach(r => (r.targets || []).forEach(t => excluded.add(t)));
  renderDashboard();
  renderTable();
}});

// File table
function renderTable() {{
  const maxTok = Math.max(1, ...REPORT.nodes.map(n => n.tokens));
  const rows = REPORT.nodes
    .filter(n => !tableQuery || n.id.toLowerCase().includes(tableQuery) || n.language.toLowerCase().includes(tableQuery))
    .sort((a, b) => {{
      const av = a[sortKey], bv = b[sortKey];
      return typeof av === "string" ? av.localeCompare(bv) * sortDir : (av - bv) * sortDir;
    }});

  document.getElementById("fileTableBody").innerHTML = rows.map(n => {{
    const ex = excluded.has(n.id);
    const w = Math.max(3, Math.round((n.tokens / maxTok) * 100));
    return `
      <tr class="${{ex ? "excluded" : ""}}">
        <td><input type="checkbox" class="inc-box" data-id="${{n.id}}" ${{ex ? "" : "checked"}} /></td>
        <td class="mono">${{n.id}} ${{n.is_entrypoint ? '<span class="tag entry">entry</span>' : ""}}</td>
        <td><span class="tag">${{n.language}}</span></td>
        <td class="num">${{fmt(n.lines)}}</td>
        <td class="num">${{fmt(n.tokens)}}</td>
        <td class="num" style="color:var(--text-2)">${{n.token_share}}%</td>
        <td><div class="bar-bg"><div class="bar-fg" style="width:${{w}}%"></div></div></td>
        <td class="num" style="color:var(--text-2)">${{n.in_degree}}</td>
      </tr>
    `;
  }}).join("");
}}

document.getElementById("fileTableBody").addEventListener("change", (e) => {{
  if (!e.target.classList.contains("inc-box")) return;
  const id = e.target.dataset.id;
  if (e.target.checked) excluded.delete(id);
  else excluded.add(id);
  renderDashboard();
  renderTable();
}});
document.querySelectorAll("th[data-sort]").forEach(th => {{
  th.addEventListener("click", () => {{
    const k = th.dataset.sort;
    if (sortKey === k) sortDir *= -1;
    else {{ sortKey = k; sortDir = k === "id" || k === "language" ? 1 : -1; }}
    renderTable();
  }});
}});
document.getElementById("tableFilter").addEventListener("input", e => {{
  tableQuery = e.target.value.trim().toLowerCase();
  renderTable();
}});
document.getElementById("resetExBtn").addEventListener("click", () => {{
  excluded.clear();
  renderDashboard();
  renderTable();
}});
document.getElementById("modelSelect").addEventListener("change", renderDashboard);

// Reading order
document.getElementById("readingList").innerHTML = REPORT.reading_order.map(r => `
  <div data-jump="${{r.path}}" style="display:flex;gap:10px;align-items:center;padding:8px 10px;border:1px solid var(--border);border-radius:8px;cursor:pointer;background:var(--bg)">
    <span class="mono" style="width:22px;height:22px;border-radius:6px;background:var(--accent-soft);color:var(--accent);display:grid;place-items:center;font-weight:700;flex-shrink:0">${{r.step}}</span>
    <div style="min-width:0;flex:1">
      <div class="mono" style="font-size:12px;font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${{r.path}}</div>
      <div style="font-size:11px;color:var(--text-2)">${{r.reason}} · ~${{fmt(r.tokens)}} tok</div>
    </div>
  </div>
`).join("");
document.getElementById("readingList").addEventListener("click", (e) => {{
  const row = e.target.closest("[data-jump]");
  if (!row) return;
  document.querySelector('.nav-btn[data-tab="graph"]').click();
  const n = nodeById.get(row.dataset.jump);
  if (n) {{ selectNode(n); cam.x = -n.x * cam.zoom; cam.y = -n.y * cam.zoom; }}
}});

// Copy helpers
async function copyText(text, btn) {{
  const orig = btn.textContent;
  try {{ await navigator.clipboard.writeText(text); }}
  catch {{
    const ta = document.createElement("textarea");
    ta.value = text; document.body.appendChild(ta); ta.select();
    document.execCommand("copy"); ta.remove();
  }}
  btn.textContent = "Copied!";
  setTimeout(() => (btn.textContent = orig), 1400);
}}

const llmText = document.getElementById("llmMapText");
llmText.value = REPORT.llm_map || "";
document.getElementById("mapBadge").textContent =
  `~${{fmt(REPORT.summary.llm_map_tokens)}} tok (-${{REPORT.summary.compression_pct}}%)`;
document.getElementById("copyMapBtn").addEventListener("click", e => copyText(llmText.value, e.target));
document.getElementById("copyMapTop").addEventListener("click", e => copyText(llmText.value, e.target));
document.getElementById("copyIgnoreBtn").addEventListener("click", e =>
  copyText(document.getElementById("ignorePreview").textContent, e.target)
);
document.getElementById("downloadMapBtn").addEventListener("click", () => {{
  const blob = new Blob([llmText.value], {{ type: "text/markdown;charset=utf-8" }});
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = `${{REPORT.repo_name}}-llm-map.md`;
  a.click();
}});

// Animated Flow Graph
const canvas = document.getElementById("graphCanvas");
const ctx = canvas.getContext("2d");
const nodeById = new Map();
const nodes = REPORT.nodes.map((n, i) => {{
  const a = (i / Math.max(1, REPORT.nodes.length)) * Math.PI * 2;
  const r = 160 + (i % 4) * 58;
  const obj = {{
    ...n,
    x: Math.cos(a) * r,
    y: Math.sin(a) * r,
    vx: 0,
    vy: 0,
    w: Math.max(126, Math.min(206, n.label.length * 7.6 + 48)),
    h: 44,
  }};
  nodeById.set(n.id, obj);
  return obj;
}});
const edges = REPORT.edges
  .map((e, i) => ({{ source: nodeById.get(e.source), target: nodeById.get(e.target), phase: (i * 0.19) % 1 }}))
  .filter(e => e.source && e.target);

let selectedNode = null;
let hoverNode = null;
let dragNode = null;
let panning = false;
let lastMouse = {{ x: 0, y: 0 }};
let cam = {{ x: 0, y: 0, zoom: 1 }};
let graphQuery = "";

function resizeCanvas() {{
  const dpr = window.devicePixelRatio || 1;
  const rect = canvas.getBoundingClientRect();
  if (rect.width <= 0 || rect.height <= 0) return;
  canvas.width = Math.floor(rect.width * dpr);
  canvas.height = Math.floor(rect.height * dpr);
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
}}
window.addEventListener("resize", resizeCanvas);

function screenToWorld(sx, sy) {{
  const rect = canvas.getBoundingClientRect();
  return {{ x: (sx - rect.width / 2 - cam.x) / cam.zoom, y: (sy - rect.height / 2 - cam.y) / cam.zoom }};
}}

function hitTest(wx, wy) {{
  for (let i = nodes.length - 1; i >= 0; i--) {{
    const n = nodes[i];
    if (wx >= n.x - n.w / 2 && wx <= n.x + n.w / 2 && wy >= n.y - n.h / 2 && wy <= n.y + n.h / 2) return n;
  }}
  return null;
}}

function selectNode(node) {{
  selectedNode = node;
  if (!node) return;
  const incoming = edges.filter(e => e.target === node).map(e => e.source.id);
  const outgoing = edges.filter(e => e.source === node).map(e => e.target.id);
  const chips = arr => arr.length
    ? `<div class="chips">${{arr.map(x => `<span class="chip">${{x}}</span>`).join("")}}</div>`
    : `<div style="font-size:11.5px;color:var(--text-3);margin-top:4px">None</div>`;
  document.getElementById("inspectorPanel").innerHTML = `
    <div class="card-title">Selected Module</div>
    <div class="mono" style="font-size:13px;font-weight:700;color:var(--accent);margin:6px 0 10px;word-break:break-all">${{node.id}}</div>
    <div class="chips" style="margin-bottom:14px">
      <span class="chip">${{node.language}}</span>
      <span class="chip">${{fmt(node.lines)}} lines</span>
      <span class="chip">~${{fmt(node.tokens)}} tok (${{node.token_share}}%)</span>
    </div>
    <div class="card-title" style="margin-top:14px">Imported By (${{incoming.length}})</div>
    ${{chips(incoming)}}
    <div class="card-title" style="margin-top:14px">Imports Internal (${{outgoing.length}})</div>
    ${{chips(outgoing)}}
    <div class="card-title" style="margin-top:14px">Classes (${{node.classes.length}})</div>
    ${{chips(node.classes.slice(0, 15))}}
    <div class="card-title" style="margin-top:14px">Functions (${{node.functions.length}})</div>
    ${{chips(node.functions.slice(0, 18))}}
  `;
}}

document.getElementById("graphSearch").addEventListener("input", e => {{ graphQuery = e.target.value.trim().toLowerCase(); }});
document.getElementById("resetCamBtn").addEventListener("click", () => {{
  cam = {{ x: 0, y: 0, zoom: 1 }}; graphQuery = ""; document.getElementById("graphSearch").value = "";
}});

canvas.addEventListener("mousedown", e => {{
  const rect = canvas.getBoundingClientRect();
  const w = screenToWorld(e.clientX - rect.left, e.clientY - rect.top);
  lastMouse = {{ x: e.clientX, y: e.clientY }};
  const hit = hitTest(w.x, w.y);
  if (hit) {{ dragNode = hit; selectNode(hit); return; }}
  panning = true;
}});
window.addEventListener("mousemove", e => {{
  const rect = canvas.getBoundingClientRect();
  if (dragNode) {{
    const w = screenToWorld(e.clientX - rect.left, e.clientY - rect.top);
    dragNode.x = w.x; dragNode.y = w.y; dragNode.vx = 0; dragNode.vy = 0;
  }} else if (panning) {{
    cam.x += e.clientX - lastMouse.x; cam.y += e.clientY - lastMouse.y;
    lastMouse = {{ x: e.clientX, y: e.clientY }};
  }} else if (rect.width > 0) {{
    const w = screenToWorld(e.clientX - rect.left, e.clientY - rect.top);
    hoverNode = hitTest(w.x, w.y);
  }}
}});
window.addEventListener("mouseup", () => {{ dragNode = null; panning = false; }});
canvas.addEventListener("wheel", e => {{
  e.preventDefault();
  cam.zoom = Math.max(0.3, Math.min(3.0, cam.zoom * (e.deltaY < 0 ? 1.1 : 0.9)));
}}, {{ passive: false }});

let simSteps = 220;
function stepSim() {{
  if (simSteps <= 0 && !dragNode) return;
  if (simSteps > 0) simSteps--;
  for (let i = 0; i < nodes.length; i++) {{
    const a = nodes[i];
    a.vx += -a.x * 0.006; a.vy += -a.y * 0.006;
    for (let j = i + 1; j < nodes.length; j++) {{
      const b = nodes[j];
      const dx = a.x - b.x, dy = a.y - b.y;
      const d2 = dx * dx + dy * dy + 500;
      const d = Math.sqrt(d2);
      const f = 15000 / d2;
      a.vx += (dx / d) * f; a.vy += (dy / d) * f;
      b.vx -= (dx / d) * f; b.vy -= (dy / d) * f;
    }}
  }}
  for (const e of edges) {{
    const dx = e.target.x - e.source.x, dy = e.target.y - e.source.y;
    const d = Math.sqrt(dx * dx + dy * dy) || 1;
    const f = (d - 205) * 0.015;
    e.source.vx += (dx / d) * f; e.source.vy += (dy / d) * f;
    e.target.vx -= (dx / d) * f; e.target.vy -= (dy / d) * f;
  }}
  for (const n of nodes) {{
    if (n === dragNode) continue;
    n.vx *= 0.8; n.vy *= 0.8; n.x += n.vx; n.y += n.vy;
  }}
}}

function matchGraph(n) {{
  if (!graphQuery) return true;
  return n.id.toLowerCase().includes(graphQuery)
    || n.classes.some(c => c.toLowerCase().includes(graphQuery))
    || n.functions.some(f => f.toLowerCase().includes(graphQuery));
}}

function drawGraph(now) {{
  stepSim();
  const rect = canvas.getBoundingClientRect();
  if (rect.width > 0 && rect.height > 0) {{
    const cs = getComputedStyle(document.documentElement);
    const cSurface = cs.getPropertyValue("--surface").trim();
    const cBorder = cs.getPropertyValue("--border").trim();
    const cText = cs.getPropertyValue("--text").trim();
    const cMuted = cs.getPropertyValue("--text-3").trim();
    const cAccent = cs.getPropertyValue("--accent").trim();
    const cOk = cs.getPropertyValue("--ok").trim();

    const focus = hoverNode || selectedNode;
    const neighbors = new Set();
    if (focus) {{
      neighbors.add(focus);
      edges.forEach(e => {{
        if (e.source === focus) neighbors.add(e.target);
        if (e.target === focus) neighbors.add(e.source);
      }});
    }}

    ctx.clearRect(0, 0, rect.width, rect.height);
    ctx.save();
    ctx.translate(rect.width / 2 + cam.x, rect.height / 2 + cam.y);
    ctx.scale(cam.zoom, cam.zoom);

    const t = (now * 0.00035) % 1;
    for (const e of edges) {{
      const hi = focus && (e.source === focus || e.target === focus);
      ctx.beginPath();
      ctx.moveTo(e.source.x, e.source.y);
      ctx.lineTo(e.target.x, e.target.y);
      ctx.strokeStyle = hi ? cAccent : cBorder;
      ctx.lineWidth = hi ? 2 : 1.1;
      ctx.globalAlpha = focus && !hi ? 0.25 : 0.9;
      ctx.stroke();

      // Animated data-flow pulse particle along edge
      const p = (t + e.phase) % 1;
      const px = e.source.x + (e.target.x - e.source.x) * p;
      const py = e.source.y + (e.target.y - e.source.y) * p;
      ctx.beginPath();
      ctx.arc(px, py, hi ? 3.2 : 2.1, 0, Math.PI * 2);
      ctx.fillStyle = hi ? cAccent : cMuted;
      ctx.fill();
    }}

    for (const n of nodes) {{
      const isFocus = n === selectedNode || n === hoverNode;
      const dim = !matchGraph(n) || (focus && !neighbors.has(n));
      ctx.globalAlpha = dim ? 0.22 : 1.0;
      const x = n.x - n.w / 2, y = n.y - n.h / 2;
      ctx.fillStyle = cSurface;
      ctx.strokeStyle = isFocus ? cAccent : (n.is_entrypoint ? cOk : cBorder);
      ctx.lineWidth = isFocus ? 2 : 1.1;
      ctx.beginPath();
      ctx.roundRect(x, y, n.w, n.h, 8);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = cText;
      ctx.font = "700 11.5px ui-monospace, Consolas, monospace";
      ctx.fillText(n.label.slice(0, 22), x + 11, y + 19);
      ctx.fillStyle = cMuted;
      ctx.font = "10.5px ui-monospace, Consolas, monospace";
      ctx.fillText(`~${{fmt(n.tokens)}} tok · ${{n.language}}`, x + 11, y + 34);
    }}
    ctx.restore();
  }}
  requestAnimationFrame(drawGraph);
}}

renderAdvisor();
renderDashboard();
renderTable();
if (REPORT.reading_order.length > 0) {{
  const first = nodeById.get(REPORT.reading_order[0].path);
  if (first) selectNode(first);
}}
requestAnimationFrame(drawGraph);
</script>
</body>
</html>
"""
