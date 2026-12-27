"""Self-contained, zero-CDN, precision-engineered HTML Token Audit & Architecture Studio."""

from __future__ import annotations

import html
import json
from typing import Any


def render_html(report: dict[str, Any]) -> str:
    """Render a standalone, high-density engineering dashboard (zero neon/slop)."""
    title = html.escape(str(report.get("repo_name", "Repository")))
    data_json = json.dumps(report, ensure_ascii=False).replace("</", "<\\/")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title} — RepoXRay</title>
<style>
  :root {{
    --bg: #09090b;
    --surface: #111113;
    --surface-2: #18181b;
    --border: #27272a;
    --border-strong: #3f3f46;
    --text: #fafafa;
    --text-2: #a1a1aa;
    --text-3: #71717a;
    --accent: #f97316;
    --accent-dim: rgba(249, 115, 22, 0.14);
    --ok: #22c55e;
    --warn: #eab308;
    --danger: #ef4444;
    --mono: ui-monospace, SFMono-Regular, "Cascadia Code", Consolas, monospace;
    --sans: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  }}
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0;
    padding: 0;
    background: var(--bg);
    color: var(--text);
    font-family: var(--sans);
    font-size: 13px;
    line-height: 1.45;
    -webkit-font-smoothing: antialiased;
  }}
  body {{
    min-height: 100vh;
    display: flex;
    flex-direction: column;
  }}
  /* Top Navigation Bar */
  header {{
    position: sticky;
    top: 0;
    z-index: 20;
    background: rgba(9, 9, 11, 0.92);
    backdrop-filter: blur(8px);
    border-bottom: 1px solid var(--border);
    padding: 0 20px;
    height: 52px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
  }}
  .brand {{
    display: flex;
    align-items: center;
    gap: 10px;
    font-weight: 600;
    letter-spacing: -0.02em;
    white-space: nowrap;
  }}
  .mark {{
    width: 22px;
    height: 22px;
    border: 1px solid var(--border-strong);
    background: var(--surface-2);
    border-radius: 5px;
    display: grid;
    place-items: center;
    font-family: var(--mono);
    font-size: 11px;
    font-weight: 700;
    color: var(--accent);
  }}
  .sep {{ color: var(--border-strong); }}
  .repo-name {{ font-family: var(--mono); font-size: 13px; color: var(--text); }}

  .tabs {{
    display: flex;
    align-items: center;
    gap: 4px;
    background: var(--surface);
    border: 1px solid var(--border);
    padding: 3px;
    border-radius: 7px;
  }}
  .tab {{
    border: none;
    background: transparent;
    color: var(--text-2);
    padding: 5px 12px;
    border-radius: 5px;
    font-size: 12px;
    font-weight: 500;
    cursor: pointer;
    transition: color .12s, background .12s;
  }}
  .tab:hover {{ color: var(--text); }}
  .tab.active {{
    background: var(--surface-2);
    color: var(--text);
    box-shadow: inset 0 0 0 1px var(--border-strong);
  }}

  .actions {{
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  select, input[type="search"] {{
    background: var(--surface);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 5px 10px;
    font-size: 12px;
    font-family: var(--sans);
    outline: none;
  }}
  select:focus, input[type="search"]:focus {{ border-color: var(--border-strong); }}
  .btn {{
    background: var(--surface);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 5px 11px;
    font-size: 12px;
    font-weight: 500;
    cursor: pointer;
  }}
  .btn:hover {{ background: var(--surface-2); border-color: var(--border-strong); }}
  .btn-accent {{
    background: var(--text);
    color: var(--bg);
    border-color: var(--text);
    font-weight: 600;
  }}
  .btn-accent:hover {{ background: #e4e4e7; border-color: #e4e4e7; }}

  /* Layout Containers */
  .view {{ display: none; flex: 1; }}
  .view.active {{ display: block; }}
  .container {{
    max-width: 1320px;
    margin: 0 auto;
    padding: 20px;
  }}

  /* KPI Strip */
  .kpi-grid {{
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: 1px;
    background: var(--border);
    border: 1px solid var(--border);
    border-radius: 8px;
    overflow: hidden;
    margin-bottom: 18px;
  }}
  @media (max-width: 960px) {{
    .kpi-grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
  }}
  .kpi {{
    background: var(--surface);
    padding: 14px 16px;
  }}
  .kpi-label {{
    font-size: 11px;
    color: var(--text-3);
    text-transform: uppercase;
    letter-spacing: 0.06em;
    margin-bottom: 6px;
  }}
  .kpi-val {{
    font-family: var(--mono);
    font-size: 20px;
    font-weight: 600;
    letter-spacing: -0.03em;
  }}
  .kpi-sub {{
    font-size: 11.5px;
    color: var(--text-2);
    margin-top: 3px;
  }}
  .kpi-val.ok {{ color: var(--ok); }}
  .kpi-val.accent {{ color: var(--accent); }}

  /* Two-Column Audit Grid */
  .audit-grid {{
    display: grid;
    grid-template-columns: 1fr 340px;
    gap: 16px;
    align-items: start;
  }}
  @media (max-width: 1020px) {{
    .audit-grid {{ grid-template-columns: 1fr; }}
  }}
  .card {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    overflow: hidden;
    margin-bottom: 16px;
  }}
  .card-head {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding: 11px 14px;
    border-bottom: 1px solid var(--border);
    background: var(--surface);
  }}
  .card-title {{
    font-size: 12px;
    font-weight: 600;
    letter-spacing: -0.01em;
    color: var(--text);
  }}
  .card-body {{ padding: 14px; }}

  /* Segmented Stacked Bar */
  .stack-bar {{
    display: flex;
    height: 8px;
    border-radius: 4px;
    overflow: hidden;
    background: var(--surface-2);
    gap: 1px;
    margin-bottom: 12px;
  }}
  .folder-list {{
    display: flex;
    flex-direction: column;
    gap: 8px;
  }}
  .folder-row {{
    display: grid;
    grid-template-columns: 12px 1fr auto auto;
    align-items: center;
    gap: 8px;
    font-size: 12px;
  }}
  .swatch {{ width: 8px; height: 8px; border-radius: 2px; }}
  .mono {{ font-family: var(--mono); }}
  .muted {{ color: var(--text-2); }}
  .dim {{ color: var(--text-3); }}

  /* Budget Meter */
  .meter {{
    height: 6px;
    background: var(--surface-2);
    border-radius: 3px;
    overflow: hidden;
    margin: 10px 0 8px;
  }}
  .meter-fill {{
    height: 100%;
    background: var(--accent);
    transition: width .2s ease;
  }}
  .meter-fill.ok {{ background: var(--ok); }}
  .meter-fill.danger {{ background: var(--danger); }}

  /* Token Table */
  .table-wrap {{ overflow-x: auto; }}
  table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 12px;
  }}
  th {{
    text-align: left;
    font-size: 11px;
    font-weight: 500;
    color: var(--text-3);
    text-transform: uppercase;
    letter-spacing: 0.05em;
    padding: 9px 12px;
    border-bottom: 1px solid var(--border);
    cursor: pointer;
    user-select: none;
    white-space: nowrap;
  }}
  th:hover {{ color: var(--text); }}
  td {{
    padding: 8px 12px;
    border-bottom: 1px solid #1c1c20;
    vertical-align: middle;
  }}
  tr:hover td {{ background: var(--surface-2); }}
  tr.excluded td {{ opacity: 0.38; text-decoration: line-through; }}
  .num {{ text-align: right; font-family: var(--mono); white-space: nowrap; }}
  .bar-cell {{ width: 96px; }}
  .mini-bar {{
    height: 4px;
    background: var(--surface-2);
    border-radius: 2px;
    overflow: hidden;
  }}
  .mini-bar > div {{ height: 100%; background: var(--accent); }}
  .pill {{
    display: inline-block;
    font-family: var(--mono);
    font-size: 10.5px;
    padding: 1px 6px;
    border-radius: 4px;
    border: 1px solid var(--border);
    color: var(--text-2);
    background: var(--bg);
  }}
  .pill.entry {{ border-color: rgba(34, 197, 94, 0.45); color: var(--ok); }}

  /* Reading Order */
  .step-item {{
    display: flex;
    gap: 10px;
    padding: 9px 0;
    border-bottom: 1px solid #1c1c20;
    cursor: pointer;
  }}
  .step-item:last-child {{ border-bottom: none; }}
  .step-num {{
    width: 20px;
    height: 20px;
    border-radius: 4px;
    background: var(--surface-2);
    border: 1px solid var(--border);
    display: grid;
    place-items: center;
    font-family: var(--mono);
    font-size: 11px;
    color: var(--text-2);
    flex-shrink: 0;
  }}
  .step-item:hover .step-num {{ border-color: var(--accent); color: var(--accent); }}

  /* Graph View */
  .graph-layout {{
    display: grid;
    grid-template-columns: 1fr 340px;
    height: calc(100vh - 52px);
  }}
  @media (max-width: 960px) {{
    .graph-layout {{ grid-template-columns: 1fr; height: auto; }}
    .graph-stage {{ height: 520px; }}
  }}
  .graph-stage {{
    position: relative;
    background:
      radial-gradient(#27272a 1px, transparent 1px) 0 0 / 22px 22px,
      var(--bg);
    overflow: hidden;
  }}
  canvas {{ width: 100%; height: 100%; display: block; cursor: grab; }}
  canvas:active {{ cursor: grabbing; }}
  .graph-toolbar {{
    position: absolute;
    left: 14px;
    top: 14px;
    display: flex;
    gap: 8px;
  }}
  .graph-hint {{
    position: absolute;
    left: 14px;
    bottom: 14px;
    font-size: 11px;
    color: var(--text-3);
    background: rgba(9, 9, 11, 0.88);
    border: 1px solid var(--border);
    padding: 4px 9px;
    border-radius: 5px;
  }}
  .inspector {{
    background: var(--surface);
    border-left: 1px solid var(--border);
    padding: 16px;
    overflow-y: auto;
  }}
  .chip-list {{ display: flex; flex-wrap: wrap; gap: 5px; margin-top: 6px; }}
  .chip {{
    font-family: var(--mono);
    font-size: 11px;
    padding: 2px 7px;
    border-radius: 4px;
    background: var(--bg);
    border: 1px solid var(--border);
    color: var(--text-2);
  }}

  /* LLM Map View */
  .code-box {{
    width: 100%;
    min-height: 62vh;
    background: var(--bg);
    color: #d4d4d8;
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 14px;
    font-family: var(--mono);
    font-size: 12px;
    line-height: 1.55;
    resize: vertical;
  }}
</style>
</head>
<body>
<header>
  <div class="brand">
    <span class="mark">XR</span>
    <span>RepoXRay</span>
    <span class="sep">/</span>
    <span class="repo-name">{title}</span>
  </div>

  <div class="tabs" role="tablist">
    <button class="tab active" data-tab="audit">Token Audit</button>
    <button class="tab" data-tab="graph">Architecture Graph</button>
    <button class="tab" data-tab="map">Compressed LLM Map</button>
  </div>

  <div class="actions">
    <select id="modelSelect" title="Target LLM Model & Context Window">
      <option value="200000|3.0">Claude Sonnet (200K · $3/1M)</option>
      <option value="200000|15.0">Claude Opus (200K · $15/1M)</option>
      <option value="128000|2.5">GPT-4o (128K · $2.5/1M)</option>
      <option value="1000000|1.25">Gemini Pro (1M · $1.25/1M)</option>
    </select>
    <button class="btn btn-accent" id="copyMapTop">Copy LLM Map</button>
  </div>
</header>

<!-- VIEW 1: TOKEN AUDIT CENTER -->
<section class="view active" id="view-audit">
  <div class="container">
    <div class="kpi-grid" id="kpiGrid"></div>

    <div class="audit-grid">
      <div>
        <div class="card">
          <div class="card-head">
            <span class="card-title">File Token Consumption Table <span class="dim" id="selectedCount"></span></span>
            <div style="display:flex;gap:8px;align-items:center">
              <input id="tableFilter" type="search" placeholder="Filter path or language..." />
              <button class="btn" id="toggleAllBtn">Reset Selection</button>
            </div>
          </div>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th style="width:32px" title="Include in simulated context">Inc</th>
                  <th data-sort="id">File Path</th>
                  <th data-sort="language">Lang</th>
                  <th data-sort="lines" class="num">Lines</th>
                  <th data-sort="tokens" class="num">Tokens</th>
                  <th data-sort="token_share" class="num">Share</th>
                  <th class="bar-cell">Weight</th>
                  <th data-sort="in_degree" class="num">In-Deps</th>
                </tr>
              </thead>
              <tbody id="fileTableBody"></tbody>
            </table>
          </div>
        </div>
      </div>

      <div>
        <div class="card">
          <div class="card-head">
            <span class="card-title">Context Window &amp; Cost Simulator</span>
          </div>
          <div class="card-body">
            <div style="display:flex;justify-content:space-between;font-size:12px">
              <span class="muted">Selected files load</span>
              <span class="mono" id="ctxPctLabel">0%</span>
            </div>
            <div class="meter"><div class="meter-fill" id="ctxMeter"></div></div>
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px">
              <div style="background:var(--bg);border:1px solid var(--border);border-radius:6px;padding:10px">
                <div class="dim" style="font-size:11px">1x Context Load</div>
                <div class="mono" style="font-size:15px;font-weight:600;margin-top:3px" id="costOnce">$0.000</div>
              </div>
              <div style="background:var(--bg);border:1px solid var(--border);border-radius:6px;padding:10px">
                <div class="dim" style="font-size:11px">50-Turn Session</div>
                <div class="mono" style="font-size:15px;font-weight:600;margin-top:3px;color:var(--accent)" id="costSession">$0.00</div>
              </div>
            </div>
            <div class="dim" style="font-size:11.5px;margin-top:10px" id="mapSavingNote"></div>
          </div>
        </div>

        <div class="card">
          <div class="card-head">
            <span class="card-title">Token Share by Folder</span>
          </div>
          <div class="card-body">
            <div class="stack-bar" id="folderStack"></div>
            <div class="folder-list" id="folderList"></div>
          </div>
        </div>

        <div class="card">
          <div class="card-head">
            <span class="card-title">Start Here (Reading Order)</span>
          </div>
          <div class="card-body" style="padding-top:4px;padding-bottom:4px" id="readingOrder"></div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- VIEW 2: ARCHITECTURE GRAPH -->
<section class="view" id="view-graph">
  <div class="graph-layout">
    <div class="graph-stage">
      <canvas id="graphCanvas"></canvas>
      <div class="graph-toolbar">
        <input id="graphSearch" type="search" placeholder="Search node, class, fn..." />
        <button class="btn" id="resetCamBtn">Reset Camera</button>
      </div>
      <div class="graph-hint">Drag nodes · Scroll to zoom · Click box to inspect dependencies</div>
    </div>
    <aside class="inspector" id="inspectorPanel">
      <div class="card-title" style="margin-bottom:8px">Node Inspector</div>
      <div class="muted">Click any module box in the graph to inspect incoming/outgoing dependencies, classes, functions, and token cost.</div>
    </aside>
  </div>
</section>

<!-- VIEW 3: COMPRESSED LLM MAP -->
<section class="view" id="view-map">
  <div class="container">
    <div class="card">
      <div class="card-head">
        <span class="card-title">Compressed AI Context Map <span class="mono" style="color:var(--ok);margin-left:8px" id="mapBadge"></span></span>
        <div style="display:flex;gap:8px">
          <button class="btn" id="downloadMapBtn">Download .md</button>
          <button class="btn btn-accent" id="copyMapBtn">Copy to Clipboard</button>
        </div>
      </div>
      <div class="card-body">
        <textarea id="llmMapText" class="code-box" readonly></textarea>
      </div>
    </div>
  </div>
</section>

<script>
const REPORT = {data_json};
const PALETTE = ["#f97316", "#e4e4e7", "#71717a", "#22c55e", "#eab308", "#38bdf8", "#a1a1aa", "#ef4444"];
function fmt(n) {{ return Number(n || 0).toLocaleString("en-US"); }}

// Tabs
document.querySelectorAll(".tab").forEach(btn => {{
  btn.addEventListener("click", () => {{
    document.querySelectorAll(".tab").forEach(b => b.classList.remove("active"));
    document.querySelectorAll(".view").forEach(v => v.classList.remove("active"));
    btn.classList.add("active");
    document.getElementById("view-" + btn.dataset.tab).classList.add("active");
    if (btn.dataset.tab === "graph") {{ resizeCanvas(); }}
  }});
}});

// State for interactive token budget exclusion
const excluded = new Set();
let sortKey = "tokens";
let sortDir = -1;
let tableQuery = "";

function getModel() {{
  const [limit, price] = document.getElementById("modelSelect").value.split("|").map(Number);
  return {{ limit, price }};
}}

function renderKPIsAndBudget() {{
  const s = REPORT.summary;
  const activeNodes = REPORT.nodes.filter(n => !excluded.has(n.id));
  const activeTokens = activeNodes.reduce((a, b) => a + b.tokens, 0);
  const savedByExclude = s.total_tokens - activeTokens;
  const {{ limit, price }} = getModel();

  const pct = (activeTokens / limit) * 100;
  const costOnce = (activeTokens / 1_000_000) * price;
  const cost50 = costOnce * 50;
  const mapCost50 = ((s.llm_map_tokens / 1_000_000) * price) * 50;

  document.getElementById("kpiGrid").innerHTML = `
    <div class="kpi">
      <div class="kpi-label">Active Context</div>
      <div class="kpi-val accent">${{fmt(activeTokens)}}</div>
      <div class="kpi-sub">${{activeNodes.length}} / ${{s.total_files}} files ${{savedByExclude > 0 ? `(-${{fmt(savedByExclude)}} tok)` : ""}}</div>
    </div>
    <div class="kpi">
      <div class="kpi-label">Compressed LLM Map</div>
      <div class="kpi-val ok">${{fmt(s.llm_map_tokens)}}</div>
      <div class="kpi-sub">-${{s.compression_pct}}% vs full repo</div>
    </div>
    <div class="kpi">
      <div class="kpi-label">Lines of Code</div>
      <div class="kpi-val">${{fmt(s.total_lines)}}</div>
      <div class="kpi-sub">${{REPORT.languages.length}} language(s)</div>
    </div>
    <div class="kpi">
      <div class="kpi-label">Dependency Edges</div>
      <div class="kpi-val">${{fmt(s.total_edges)}}</div>
      <div class="kpi-sub">Internal module links</div>
    </div>
    <div class="kpi">
      <div class="kpi-label">50-Turn Input Est.</div>
      <div class="kpi-val">$${{cost50.toFixed(2)}}</div>
      <div class="kpi-sub">With LLM Map: $${{mapCost50.toFixed(3)}}</div>
    </div>
  `;

  document.getElementById("ctxPctLabel").textContent = `${{pct.toFixed(1)}}% of ${{fmt(limit)}}`;
  const meter = document.getElementById("ctxMeter");
  meter.style.width = `${{Math.min(100, Math.max(1.5, pct))}}%`;
  meter.className = "meter-fill" + (pct > 80 ? " danger" : pct < 30 ? " ok" : "");
  document.getElementById("costOnce").textContent = `$${{costOnce.toFixed(4)}}`;
  document.getElementById("costSession").textContent = `$${{cost50.toFixed(2)}}`;
  document.getElementById("mapSavingNote").textContent =
    `Tip: Uncheck heavy files in the table to simulate .cursorignore / .claudeignore savings, or paste the Compressed LLM Map (~${{fmt(s.llm_map_tokens)}} tok).`;
  document.getElementById("selectedCount").textContent =
    excluded.size > 0 ? `(${{excluded.size}} excluded)` : "";
}}

function renderTable() {{
  const maxTok = Math.max(1, ...REPORT.nodes.map(n => n.tokens));
  const rows = REPORT.nodes
    .filter(n => !tableQuery || n.id.toLowerCase().includes(tableQuery) || n.language.toLowerCase().includes(tableQuery))
    .sort((a, b) => {{
      const av = a[sortKey], bv = b[sortKey];
      if (typeof av === "string") return av.localeCompare(bv) * sortDir;
      return (av - bv) * sortDir;
    }});

  const tbody = document.getElementById("fileTableBody");
  tbody.innerHTML = rows.map(n => {{
    const isEx = excluded.has(n.id);
    const w = Math.max(2, Math.round((n.tokens / maxTok) * 100));
    return `
      <tr class="${{isEx ? "excluded" : ""}}" data-id="${{n.id}}">
        <td><input type="checkbox" class="inc-box" data-id="${{n.id}}" ${{isEx ? "" : "checked"}} /></td>
        <td class="mono">${{n.id}} ${{n.is_entrypoint ? '<span class="pill entry">entry</span>' : ""}}</td>
        <td><span class="pill">${{n.language}}</span></td>
        <td class="num">${{fmt(n.lines)}}</td>
        <td class="num">${{fmt(n.tokens)}}</td>
        <td class="num muted">${{n.token_share}}%</td>
        <td class="bar-cell"><div class="mini-bar"><div style="width:${{w}}%"></div></div></td>
        <td class="num muted">${{n.in_degree}}</td>
      </tr>
    `;
  }}).join("");
}}

document.getElementById("fileTableBody").addEventListener("change", (e) => {{
  if (!e.target.classList.contains("inc-box")) return;
  const id = e.target.dataset.id;
  if (e.target.checked) excluded.delete(id);
  else excluded.add(id);
  renderKPIsAndBudget();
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

document.getElementById("tableFilter").addEventListener("input", (e) => {{
  tableQuery = e.target.value.trim().toLowerCase();
  renderTable();
}});
document.getElementById("toggleAllBtn").addEventListener("click", () => {{
  excluded.clear();
  renderKPIsAndBudget();
  renderTable();
}});
document.getElementById("modelSelect").addEventListener("change", renderKPIsAndBudget);

// Folder breakdown
document.getElementById("folderStack").innerHTML = REPORT.folders.slice(0, 8).map((f, i) =>
  `<div style="width:${{Math.max(2, f.share)}}%;background:${{PALETTE[i % PALETTE.length]}}" title="${{f.name}}: ${{f.share}}%"></div>`
).join("");
document.getElementById("folderList").innerHTML = REPORT.folders.slice(0, 10).map((f, i) => `
  <div class="folder-row">
    <span class="swatch" style="background:${{PALETTE[i % PALETTE.length]}}"></span>
    <span class="mono">${{f.name}}</span>
    <span class="mono muted">~${{fmt(f.tokens)}}</span>
    <span class="mono dim">${{f.share}}%</span>
  </div>
`).join("");

// Reading order
document.getElementById("readingOrder").innerHTML = REPORT.reading_order.map(r => `
  <div class="step-item" data-jump="${{r.path}}">
    <span class="step-num">${{r.step}}</span>
    <div style="min-width:0;flex:1">
      <div class="mono" style="font-size:12px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${{r.path}}</div>
      <div class="dim" style="font-size:11px">${{r.reason}} · ~${{fmt(r.tokens)}} tok</div>
    </div>
  </div>
`).join("");

document.getElementById("readingOrder").addEventListener("click", (e) => {{
  const item = e.target.closest("[data-jump]");
  if (!item) return;
  document.querySelector('.tab[data-tab="graph"]').click();
  const node = nodeById.get(item.dataset.jump);
  if (node) {{ selectNode(node); cam.x = -node.x * cam.zoom; cam.y = -node.y * cam.zoom; }}
}});

// LLM Map controls
const llmText = document.getElementById("llmMapText");
llmText.value = REPORT.llm_map || "";
document.getElementById("mapBadge").textContent =
  `~${{fmt(REPORT.summary.llm_map_tokens)}} tok (-${{REPORT.summary.compression_pct}}%)`;

async function copyMap(btn) {{
  const orig = btn.textContent;
  try {{ await navigator.clipboard.writeText(llmText.value); }}
  catch {{ llmText.select(); document.execCommand("copy"); }}
  btn.textContent = "Copied";
  setTimeout(() => (btn.textContent = orig), 1400);
}}
document.getElementById("copyMapBtn").addEventListener("click", (e) => copyMap(e.target));
document.getElementById("copyMapTop").addEventListener("click", (e) => copyMap(e.target));
document.getElementById("downloadMapBtn").addEventListener("click", () => {{
  const blob = new Blob([llmText.value], {{ type: "text/markdown;charset=utf-8" }});
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = `${{REPORT.repo_name}}-llm-map.md`;
  a.click();
}});

// Architecture Graph (precision box nodes + directed arrows)
const canvas = document.getElementById("graphCanvas");
const ctx = canvas.getContext("2d");
const nodeById = new Map();
const nodes = REPORT.nodes.map((n, i) => {{
  const angle = (i / Math.max(1, REPORT.nodes.length)) * Math.PI * 2;
  const radius = 150 + (i % 4) * 55;
  const obj = {{
    ...n,
    x: Math.cos(angle) * radius,
    y: Math.sin(angle) * radius,
    vx: 0,
    vy: 0,
    w: Math.max(118, Math.min(200, n.label.length * 7.5 + 48)),
    h: 40,
  }};
  nodeById.set(n.id, obj);
  return obj;
}});
const edges = REPORT.edges
  .map(e => ({{ source: nodeById.get(e.source), target: nodeById.get(e.target) }}))
  .filter(e => e.source && e.target);

let selectedNode = null;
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
  return {{
    x: (sx - rect.width / 2 - cam.x) / cam.zoom,
    y: (sy - rect.height / 2 - cam.y) / cam.zoom,
  }};
}}

function selectNode(node) {{
  selectedNode = node;
  if (!node) return;
  const incoming = edges.filter(e => e.target === node).map(e => e.source.id);
  const outgoing = edges.filter(e => e.source === node).map(e => e.target.id);
  const chips = arr => arr.length
    ? `<div class="chip-list">${{arr.map(x => `<span class="chip">${{x}}</span>`).join("")}}</div>`
    : `<div class="dim" style="font-size:11.5px;margin-top:4px">None</div>`;

  document.getElementById("inspectorPanel").innerHTML = `
    <div class="dim" style="font-size:10.5px;text-transform:uppercase;letter-spacing:0.06em">Selected Module</div>
    <div class="mono" style="font-size:13px;font-weight:600;color:var(--accent);margin:4px 0 10px;word-break:break-all">${{node.id}}</div>
    <div style="display:flex;gap:6px;flex-wrap:wrap;margin-bottom:14px">
      <span class="pill">${{node.language}}</span>
      <span class="pill">${{fmt(node.lines)}} lines</span>
      <span class="pill">~${{fmt(node.tokens)}} tok (${{node.token_share}}%)</span>
    </div>
    <div class="card-title" style="margin-top:12px">Imported By (${{incoming.length}})</div>
    ${{chips(incoming)}}
    <div class="card-title" style="margin-top:14px">Imports Internal (${{outgoing.length}})</div>
    ${{chips(outgoing)}}
    <div class="card-title" style="margin-top:14px">Classes (${{node.classes.length}})</div>
    ${{chips(node.classes.slice(0, 15))}}
    <div class="card-title" style="margin-top:14px">Functions (${{node.functions.length}})</div>
    ${{chips(node.functions.slice(0, 18))}}
  `;
}}

document.getElementById("graphSearch").addEventListener("input", e => {{
  graphQuery = e.target.value.trim().toLowerCase();
}});
document.getElementById("resetCamBtn").addEventListener("click", () => {{
  cam = {{ x: 0, y: 0, zoom: 1 }};
  graphQuery = "";
  document.getElementById("graphSearch").value = "";
}});

canvas.addEventListener("mousedown", e => {{
  const rect = canvas.getBoundingClientRect();
  const w = screenToWorld(e.clientX - rect.left, e.clientY - rect.top);
  lastMouse = {{ x: e.clientX, y: e.clientY }};
  for (let i = nodes.length - 1; i >= 0; i--) {{
    const n = nodes[i];
    if (w.x >= n.x - n.w / 2 && w.x <= n.x + n.w / 2 && w.y >= n.y - n.h / 2 && w.y <= n.y + n.h / 2) {{
      dragNode = n;
      selectNode(n);
      return;
    }}
  }}
  panning = true;
}});
window.addEventListener("mousemove", e => {{
  if (dragNode) {{
    const rect = canvas.getBoundingClientRect();
    const w = screenToWorld(e.clientX - rect.left, e.clientY - rect.top);
    dragNode.x = w.x; dragNode.y = w.y; dragNode.vx = 0; dragNode.vy = 0;
  }} else if (panning) {{
    cam.x += e.clientX - lastMouse.x;
    cam.y += e.clientY - lastMouse.y;
    lastMouse = {{ x: e.clientX, y: e.clientY }};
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
    a.vx += -a.x * 0.006;
    a.vy += -a.y * 0.006;
    for (let j = i + 1; j < nodes.length; j++) {{
      const b = nodes[j];
      const dx = a.x - b.x, dy = a.y - b.y;
      const dist2 = dx * dx + dy * dy + 400;
      const d = Math.sqrt(dist2);
      const f = 14000 / dist2;
      a.vx += (dx / d) * f; a.vy += (dy / d) * f;
      b.vx -= (dx / d) * f; b.vy -= (dy / d) * f;
    }}
  }}
  for (const e of edges) {{
    const dx = e.target.x - e.source.x, dy = e.target.y - e.source.y;
    const d = Math.sqrt(dx * dx + dy * dy) || 1;
    const f = (d - 190) * 0.015;
    e.source.vx += (dx / d) * f; e.source.vy += (dy / d) * f;
    e.target.vx -= (dx / d) * f; e.target.vy -= (dy / d) * f;
  }}
  for (const n of nodes) {{
    if (n === dragNode) continue;
    n.vx *= 0.8; n.vy *= 0.8;
    n.x += n.vx; n.y += n.vy;
  }}
}}

function matchGraph(n) {{
  if (!graphQuery) return true;
  return n.id.toLowerCase().includes(graphQuery)
    || n.classes.some(c => c.toLowerCase().includes(graphQuery))
    || n.functions.some(f => f.toLowerCase().includes(graphQuery));
}}

function drawGraph() {{
  stepSim();
  const rect = canvas.getBoundingClientRect();
  if (rect.width > 0 && rect.height > 0) {{
    ctx.clearRect(0, 0, rect.width, rect.height);
    ctx.save();
    ctx.translate(rect.width / 2 + cam.x, rect.height / 2 + cam.y);
    ctx.scale(cam.zoom, cam.zoom);

    for (const e of edges) {{
      const hi = selectedNode && (e.source === selectedNode || e.target === selectedNode);
      ctx.beginPath();
      ctx.moveTo(e.source.x, e.source.y);
      ctx.lineTo(e.target.x, e.target.y);
      ctx.strokeStyle = hi ? "#f97316" : "#3f3f46";
      ctx.lineWidth = hi ? 1.8 : 1;
      ctx.stroke();
    }}

    for (const n of nodes) {{
      const ok = matchGraph(n);
      const isSel = n === selectedNode;
      ctx.globalAlpha = ok ? 1 : 0.18;
      const x = n.x - n.w / 2, y = n.y - n.h / 2;
      ctx.fillStyle = isSel ? "#18181b" : "#111113";
      ctx.strokeStyle = isSel ? "#f97316" : (n.is_entrypoint ? "#22c55e" : "#27272a");
      ctx.lineWidth = isSel ? 2 : 1;
      ctx.beginPath();
      ctx.roundRect(x, y, n.w, n.h, 6);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#fafafa";
      ctx.font = "600 11.5px ui-monospace, Consolas, monospace";
      ctx.fillText(n.label.slice(0, 22), x + 10, y + 17);
      ctx.fillStyle = "#71717a";
      ctx.font = "10.5px ui-monospace, Consolas, monospace";
      ctx.fillText(`~${{fmt(n.tokens)}} tok · ${{n.language}}`, x + 10, y + 32);
    }}
    ctx.restore();
  }}
  requestAnimationFrame(drawGraph);
}}

renderKPIsAndBudget();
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
