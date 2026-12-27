"""Self-contained, zero-CDN interactive dark-mode HTML X-Ray renderer."""

from __future__ import annotations

import html
import json
from typing import Any


def render_html(report: dict[str, Any]) -> str:
    """Render a complete standalone interactive HTML X-Ray dashboard."""
    title = html.escape(str(report.get("repo_name", "Repository")))
    # Safely embed JSON inside <script> tag
    data_json = json.dumps(report, ensure_ascii=False).replace("</", "<\\/")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title} — RepoXRay</title>
<style>
  :root {{
    --bg: #070b14;
    --panel: #0e1628;
    --panel-2: #131e36;
    --border: #1e2d4d;
    --text: #e2e8f0;
    --muted: #94a3b8;
    --cyan: #38bdf8;
    --indigo: #818cf8;
    --emerald: #34d399;
    --amber: #fbbf24;
    --rose: #fb7185;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    font-family: Inter, "Segoe UI", system-ui, -apple-system, sans-serif;
    background: var(--bg);
    color: var(--text);
    height: 100vh;
    display: flex;
    flex-direction: column;
    overflow: hidden;
  }}
  header {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 14px;
    padding: 10px 18px;
    background: var(--panel);
    border-bottom: 1px solid var(--border);
    flex-wrap: wrap;
  }}
  .brand {{
    display: flex;
    align-items: center;
    gap: 10px;
    font-weight: 800;
    font-size: 16px;
    letter-spacing: -0.02em;
  }}
  .brand-pill {{
    background: linear-gradient(90deg, var(--cyan), var(--indigo));
    color: #04101f;
    padding: 3px 9px;
    border-radius: 6px;
    font-size: 12px;
    font-weight: 800;
  }}
  .stats {{
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    font-size: 12px;
  }}
  .stat {{
    background: var(--panel-2);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 5px 10px;
    color: var(--muted);
  }}
  .stat b {{ color: var(--text); font-weight: 700; }}
  .stat.good b {{ color: var(--emerald); }}
  .controls {{
    display: flex;
    gap: 8px;
    align-items: center;
  }}
  input[type="search"], select {{
    background: var(--bg);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 6px 10px;
    font-size: 12px;
    outline: none;
  }}
  input[type="search"]:focus, select:focus {{ border-color: var(--cyan); }}
  button {{
    background: var(--panel-2);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 6px 11px;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    transition: border-color .15s, background .15s;
  }}
  button:hover {{ border-color: var(--cyan); background: #182747; }}
  button.primary {{
    background: linear-gradient(90deg, #0284c7, #4f46e5);
    border-color: transparent;
    color: #fff;
  }}
  button.primary:hover {{ filter: brightness(1.1); }}
  main {{
    flex: 1;
    display: grid;
    grid-template-columns: 300px 1fr 340px;
    min-height: 0;
  }}
  @media (max-width: 1020px) {{
    main {{ grid-template-columns: 1fr; overflow-y: auto; }}
    body {{ overflow: auto; height: auto; }}
    .graph-wrap {{ height: 480px; }}
  }}
  aside {{
    background: var(--panel);
    border-right: 1px solid var(--border);
    padding: 14px;
    overflow-y: auto;
    display: flex;
    flex-direction: column;
    gap: 16px;
  }}
  aside.right {{
    border-right: none;
    border-left: 1px solid var(--border);
  }}
  h3 {{
    margin: 0 0 8px 0;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--muted);
  }}
  .budget-bar {{
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 8px;
    height: 10px;
    overflow: hidden;
    margin: 8px 0 6px;
  }}
  .budget-fill {{
    height: 100%;
    background: linear-gradient(90deg, var(--emerald), var(--cyan), var(--amber), var(--rose));
    transition: width .25s ease;
  }}
  .row-item {{
    display: flex;
    flex-direction: column;
    gap: 3px;
    padding: 8px 9px;
    border-radius: 8px;
    background: var(--panel-2);
    border: 1px solid transparent;
    cursor: pointer;
    margin-bottom: 6px;
    font-size: 12px;
  }}
  .row-item:hover, .row-item.active {{ border-color: var(--cyan); }}
  .row-top {{
    display: flex;
    justify-content: space-between;
    gap: 8px;
    align-items: center;
  }}
  .mono {{ font-family: ui-monospace, SFMono-Regular, Consolas, monospace; }}
  .path {{
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 11.5px;
    color: #f8fafc;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }}
  .sub {{ font-size: 11px; color: var(--muted); }}
  .heat-bar {{
    height: 5px;
    border-radius: 4px;
    background: #1e293b;
    overflow: hidden;
    margin-top: 4px;
  }}
  .heat-fill {{ height: 100%; background: linear-gradient(90deg, var(--cyan), var(--indigo)); }}
  .graph-wrap {{
    position: relative;
    background: radial-gradient(circle at 50% 45%, #0f1b33 0%, #070b14 75%);
    overflow: hidden;
  }}
  canvas {{ width: 100%; height: 100%; display: block; cursor: grab; }}
  canvas:active {{ cursor: grabbing; }}
  .legend {{
    position: absolute;
    left: 14px;
    bottom: 14px;
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    background: rgba(14, 22, 40, 0.88);
    border: 1px solid var(--border);
    padding: 6px 10px;
    border-radius: 8px;
    font-size: 11px;
    color: var(--muted);
    pointer-events: none;
  }}
  .dot {{
    display: inline-block;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    margin-right: 4px;
  }}
  .hint {{
    position: absolute;
    right: 14px;
    bottom: 14px;
    background: rgba(14, 22, 40, 0.85);
    border: 1px solid var(--border);
    padding: 5px 10px;
    border-radius: 8px;
    font-size: 11px;
    color: var(--muted);
    pointer-events: none;
  }}
  .chip-wrap {{ display: flex; flex-wrap: wrap; gap: 5px; margin-top: 4px; }}
  .chip {{
    font-size: 11px;
    padding: 2px 7px;
    border-radius: 6px;
    background: #0b1326;
    border: 1px solid var(--border);
    color: #cbd5e1;
  }}
  textarea {{
    width: 100%;
    height: 170px;
    background: var(--bg);
    color: #cbd5e1;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 8px;
    font-size: 11px;
    resize: vertical;
  }}
</style>
</head>
<body>
<header>
  <div class="brand">
    <span class="brand-pill">RepoXRay</span>
    <span id="repoTitle">{title}</span>
  </div>
  <div class="stats" id="topStats"></div>
  <div class="controls">
    <input id="searchInput" type="search" placeholder="Filter files or symbols..." />
    <select id="ctxSelect" title="LLM Context Window">
      <option value="128000">128K Context</option>
      <option value="200000" selected>200K Context</option>
      <option value="1000000">1M Context</option>
    </select>
    <button id="resetViewBtn">Reset View</button>
    <button id="copyMapBtn" class="primary">Copy LLM Map</button>
  </div>
</header>

<main>
  <aside>
    <section>
      <h3>LLM Context Budget</h3>
      <div class="sub" id="budgetText"></div>
      <div class="budget-bar"><div class="budget-fill" id="budgetFill"></div></div>
      <div class="sub" id="compressText"></div>
    </section>

    <section>
      <h3>Start Here (Reading Order)</h3>
      <div id="readingList"></div>
    </section>

    <section>
      <h3>Token Heatmap by Folder</h3>
      <div id="folderList"></div>
    </section>
  </aside>

  <section class="graph-wrap">
    <canvas id="graphCanvas"></canvas>
    <div class="legend" id="langLegend"></div>
    <div class="hint">Drag nodes · Scroll to zoom · Click a file to inspect</div>
  </section>

  <aside class="right">
    <section id="inspector">
      <h3>File Inspector</h3>
      <div class="sub">Click any node in the graph or reading list to inspect classes, functions, token cost, and dependencies.</div>
    </section>

    <section>
      <h3>Compressed AI Context Map</h3>
      <textarea id="llmMapBox" class="mono" readonly></textarea>
    </section>
  </aside>
</main>

<script>
const REPORT = {data_json};
const LANG_COLORS = {{
  Python: "#38bdf8",
  TypeScript: "#818cf8",
  JavaScript: "#fbbf24",
  Go: "#2dd4bf",
  Rust: "#fb923c",
  Java: "#f87171",
  "C#": "#a78bfa",
  "C++": "#f472b6",
  C: "#e879f9",
  Markdown: "#34d399",
  JSON: "#94a3b8",
  YAML: "#94a3b8",
  TOML: "#94a3b8",
  HTML: "#fb7185",
  CSS: "#60a5fa",
}};
function langColor(lang) {{ return LANG_COLORS[lang] || "#cbd5e1"; }}
function fmt(n) {{ return Number(n || 0).toLocaleString("en-US"); }}

// Top stats
const s = REPORT.summary;
document.getElementById("topStats").innerHTML = `
  <span class="stat">Files <b>${{fmt(s.total_files)}}</b></span>
  <span class="stat">Lines <b>${{fmt(s.total_lines)}}</b></span>
  <span class="stat">Full Repo <b>~${{fmt(s.total_tokens)}} tok</b></span>
  <span class="stat good">LLM Map <b>~${{fmt(s.llm_map_tokens)}} tok (-${{s.compression_pct}}%)</b></span>
  <span class="stat">Edges <b>${{fmt(s.total_edges)}}</b></span>
`;

// Context budget simulator
function updateBudget() {{
  const limit = Number(document.getElementById("ctxSelect").value);
  const pct = Math.min(100, (s.total_tokens / limit) * 100);
  const mapPct = Math.min(100, (s.llm_map_tokens / limit) * 100);
  document.getElementById("budgetText").textContent =
    `Full repo uses ${{pct.toFixed(1)}}% of ${{fmt(limit)}} tokens`;
  document.getElementById("budgetFill").style.width = `${{Math.max(2, pct)}}%`;
  document.getElementById("compressText").textContent =
    `Compressed LLM Map uses only ${{mapPct.toFixed(2)}}% (${{fmt(s.llm_map_tokens)}} tok)`;
}}
document.getElementById("ctxSelect").addEventListener("change", updateBudget);
updateBudget();

// LLM map box + copy button
const llmBox = document.getElementById("llmMapBox");
llmBox.value = REPORT.llm_map || "";
document.getElementById("copyMapBtn").addEventListener("click", async () => {{
  const btn = document.getElementById("copyMapBtn");
  try {{
    await navigator.clipboard.writeText(llmBox.value);
    btn.textContent = "Copied!";
    setTimeout(() => (btn.textContent = "Copy LLM Map"), 1500);
  }} catch {{
    llmBox.select();
    document.execCommand("copy");
    btn.textContent = "Copied!";
    setTimeout(() => (btn.textContent = "Copy LLM Map"), 1500);
  }}
}});

// Language legend
document.getElementById("langLegend").innerHTML = REPORT.languages.slice(0, 8).map(l =>
  `<span><span class="dot" style="background:${{langColor(l.name)}}"></span>${{l.name}} (${{l.files}})</span>`
).join("");

// Reading order
const readingEl = document.getElementById("readingList");
readingEl.innerHTML = REPORT.reading_order.map(r => `
  <div class="row-item" data-path="${{r.path}}">
    <div class="row-top">
      <span class="path">${{r.step}}. ${{r.path}}</span>
      <span class="sub mono">~${{fmt(r.tokens)}}</span>
    </div>
    <div class="sub">${{r.reason}}</div>
  </div>
`).join("");

// Folder heatmap
const folderEl = document.getElementById("folderList");
folderEl.innerHTML = REPORT.folders.slice(0, 12).map(f => `
  <div class="row-item" data-folder="${{f.name}}">
    <div class="row-top">
      <span class="path">${{f.name}}</span>
      <span class="sub mono">${{f.share}}% · ~${{fmt(f.tokens)}}</span>
    </div>
    <div class="heat-bar"><div class="heat-fill" style="width:${{Math.max(3, f.share)}}%"></div></div>
  </div>
`).join("");

// Graph setup
const canvas = document.getElementById("graphCanvas");
const ctx = canvas.getContext("2d");
const nodeById = new Map();
const nodes = REPORT.nodes.map((n, i) => {{
  const angle = (i / Math.max(1, REPORT.nodes.length)) * Math.PI * 2;
  const radius = 120 + (i % 5) * 42;
  const obj = {{
    ...n,
    x: Math.cos(angle) * radius,
    y: Math.sin(angle) * radius,
    vx: 0,
    vy: 0,
    r: Math.max(6, Math.min(24, 6 + Math.sqrt(n.tokens || 1) * 0.22 + n.in_degree * 2)),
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
let filterText = "";

function resize() {{
  const dpr = window.devicePixelRatio || 1;
  const rect = canvas.getBoundingClientRect();
  canvas.width = Math.max(1, Math.floor(rect.width * dpr));
  canvas.height = Math.max(1, Math.floor(rect.height * dpr));
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
}}
window.addEventListener("resize", resize);
resize();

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
  const chips = (arr) => arr.length
    ? `<div class="chip-wrap">${{arr.map(x => `<span class="chip mono">${{x}}</span>`).join("")}}</div>`
    : `<div class="sub">None</div>`;

  document.getElementById("inspector").innerHTML = `
    <h3>File Inspector</h3>
    <div class="path" style="font-size:13px;color:var(--cyan);margin-bottom:6px">${{node.id}}</div>
    <div class="stats" style="margin-bottom:10px">
      <span class="stat">${{node.language}}</span>
      <span class="stat"><b>${{fmt(node.lines)}}</b> lines</span>
      <span class="stat"><b>~${{fmt(node.tokens)}}</b> tok (${{node.token_share}}%)</span>
    </div>
    <h3>Imported By (${{incoming.length}})</h3>
    ${{chips(incoming)}}
    <h3 style="margin-top:10px">Imports Internal (${{outgoing.length}})</h3>
    ${{chips(outgoing)}}
    <h3 style="margin-top:10px">Classes (${{node.classes.length}})</h3>
    ${{chips(node.classes.slice(0, 15))}}
    <h3 style="margin-top:10px">Functions (${{node.functions.length}})</h3>
    ${{chips(node.functions.slice(0, 18))}}
  `;
}}

readingEl.addEventListener("click", (e) => {{
  const row = e.target.closest("[data-path]");
  if (!row) return;
  const node = nodeById.get(row.dataset.path);
  if (node) {{
    selectNode(node);
    cam.x = -node.x * cam.zoom;
    cam.y = -node.y * cam.zoom;
  }}
}});

document.getElementById("searchInput").addEventListener("input", (e) => {{
  filterText = e.target.value.trim().toLowerCase();
}});
document.getElementById("resetViewBtn").addEventListener("click", () => {{
  cam = {{ x: 0, y: 0, zoom: 1 }};
  filterText = "";
  document.getElementById("searchInput").value = "";
}});

canvas.addEventListener("mousedown", (e) => {{
  const rect = canvas.getBoundingClientRect();
  const w = screenToWorld(e.clientX - rect.left, e.clientY - rect.top);
  lastMouse = {{ x: e.clientX, y: e.clientY }};
  for (let i = nodes.length - 1; i >= 0; i--) {{
    const n = nodes[i];
    if (Math.hypot(w.x - n.x, w.y - n.y) <= n.r + 4) {{
      dragNode = n;
      selectNode(n);
      return;
    }}
  }}
  panning = true;
}});
window.addEventListener("mousemove", (e) => {{
  if (dragNode) {{
    const rect = canvas.getBoundingClientRect();
    const w = screenToWorld(e.clientX - rect.left, e.clientY - rect.top);
    dragNode.x = w.x;
    dragNode.y = w.y;
    dragNode.vx = 0;
    dragNode.vy = 0;
  }} else if (panning) {{
    cam.x += e.clientX - lastMouse.x;
    cam.y += e.clientY - lastMouse.y;
    lastMouse = {{ x: e.clientX, y: e.clientY }};
  }}
}});
window.addEventListener("mouseup", () => {{ dragNode = null; panning = false; }});
canvas.addEventListener("wheel", (e) => {{
  e.preventDefault();
  const factor = e.deltaY < 0 ? 1.12 : 0.89;
  cam.zoom = Math.max(0.25, Math.min(3.5, cam.zoom * factor));
}}, {{ passive: false }});

// Lightweight physics simulation
let simSteps = 220;
function stepPhysics() {{
  if (simSteps <= 0 && !dragNode) return;
  if (simSteps > 0) simSteps--;
  const repulse = 2600;
  for (let i = 0; i < nodes.length; i++) {{
    const a = nodes[i];
    a.vx += -a.x * 0.008;
    a.vy += -a.y * 0.008;
    for (let j = i + 1; j < nodes.length; j++) {{
      const b = nodes[j];
      const dx = a.x - b.x;
      const dy = a.y - b.y;
      const dist2 = dx * dx + dy * dy + 25;
      const f = repulse / dist2;
      const d = Math.sqrt(dist2);
      const fx = (dx / d) * f;
      const fy = (dy / d) * f;
      a.vx += fx; a.vy += fy;
      b.vx -= fx; b.vy -= fy;
    }}
  }}
  for (const e of edges) {{
    const dx = e.target.x - e.source.x;
    const dy = e.target.y - e.source.y;
    const d = Math.sqrt(dx * dx + dy * dy) || 1;
    const force = (d - 110) * 0.015;
    const fx = (dx / d) * force;
    const fy = (dy / d) * force;
    e.source.vx += fx; e.source.vy += fy;
    e.target.vx -= fx; e.target.vy -= fy;
  }}
  for (const n of nodes) {{
    if (n === dragNode) continue;
    n.vx *= 0.82;
    n.vy *= 0.82;
    n.x += n.vx;
    n.y += n.vy;
  }}
}}

function matchesFilter(n) {{
  if (!filterText) return true;
  if (n.id.toLowerCase().includes(filterText)) return true;
  if (n.language.toLowerCase().includes(filterText)) return true;
  return n.classes.some(c => c.toLowerCase().includes(filterText))
      || n.functions.some(f => f.toLowerCase().includes(filterText));
}}

function draw() {{
  stepPhysics();
  const rect = canvas.getBoundingClientRect();
  ctx.clearRect(0, 0, rect.width, rect.height);
  ctx.save();
  ctx.translate(rect.width / 2 + cam.x, rect.height / 2 + cam.y);
  ctx.scale(cam.zoom, cam.zoom);

  // Edges
  for (const e of edges) {{
    const hi = selectedNode && (e.source === selectedNode || e.target === selectedNode);
    ctx.beginPath();
    ctx.moveTo(e.source.x, e.source.y);
    ctx.lineTo(e.target.x, e.target.y);
    ctx.strokeStyle = hi ? "rgba(56, 189, 248, 0.85)" : "rgba(148, 163, 184, 0.22)";
    ctx.lineWidth = hi ? 2 : 1;
    ctx.stroke();
  }}

  // Nodes
  for (const n of nodes) {{
    const match = matchesFilter(n);
    const isSel = n === selectedNode;
    ctx.globalAlpha = match ? 1.0 : 0.16;
    ctx.beginPath();
    ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
    ctx.fillStyle = langColor(n.language);
    ctx.fill();
    if (isSel || n.is_entrypoint) {{
      ctx.lineWidth = isSel ? 3 : 2;
      ctx.strokeStyle = isSel ? "#ffffff" : "#34d399";
      ctx.stroke();
    }}
    if (cam.zoom >= 0.65 || isSel || n.in_degree >= 2) {{
      ctx.fillStyle = "#e2e8f0";
      ctx.font = "11px ui-monospace, Consolas, monospace";
      ctx.fillText(n.label, n.x + n.r + 5, n.y + 4);
    }}
  }}
  ctx.restore();
  requestAnimationFrame(draw);
}}

if (REPORT.reading_order.length > 0) {{
  const first = nodeById.get(REPORT.reading_order[0].path);
  if (first) selectNode(first);
}}
requestAnimationFrame(draw);
</script>
</body>
</html>
"""
