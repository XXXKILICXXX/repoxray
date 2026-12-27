"""Self-contained, zero-CDN VS Code + WizTree Treemap Workbench with browser-native folder/GitHub scanning & 6-language auto-i18n."""

from __future__ import annotations

import html
import json
from typing import Any


def render_html(report: dict[str, Any]) -> str:
    """Render a zero-slop, full-viewport engineering workbench (Treemap + Flow Graph + Optimizer + MCP)."""
    title = html.escape(str(report.get("repo_name", "Repository")))
    data_json = json.dumps(report, ensure_ascii=False).replace("</", "<\\/")

    return f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title} — RepoXRay Workbench</title>
<style>
  :root, [data-theme="dark"] {{
    --bg: #0c0d10;
    --bar: #13151a;
    --sidebar: #101216;
    --hover: #1b1f27;
    --active: #222733;
    --border: #262b36;
    --text: #e6e8ec;
    --muted: #8b93a3;
    --dim: #5d6575;
    --accent: #e85d2a;
    --ok: #22c55e;
    --warn: #eab308;
    --danger: #ef4444;
    --status-bg: #151821;
    --mono: ui-monospace, SFMono-Regular, "Cascadia Code", Consolas, monospace;
    --sans: "Segoe UI", Inter, -apple-system, BlinkMacSystemFont, sans-serif;
  }}
  [data-theme="light"] {{
    --bg: #f7f6f2;
    --bar: #eeece5;
    --sidebar: #f2f0ea;
    --hover: #e5e2d9;
    --active: #dcd8cc;
    --border: #d2cec2;
    --text: #181816;
    --muted: #58554d;
    --dim: #8a8579;
    --accent: #d94e1f;
    --ok: #15803d;
    --warn: #b45309;
    --danger: #dc2626;
    --status-bg: #e8e5dc;
  }}
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0;
    padding: 0;
    height: 100%;
    overflow: hidden;
    background: var(--bg);
    color: var(--text);
    font-family: var(--sans);
    font-size: 12.5px;
    -webkit-font-smoothing: antialiased;
  }}
  body {{
    display: flex;
    flex-direction: column;
  }}

  /* Top Command Bar (IDE Style - 0px fluff) */
  header {{
    height: 42px;
    background: var(--bar);
    border-bottom: 1px solid var(--border);
    padding: 0 10px;
    display: flex;
    align-items: center;
    gap: 8px;
    flex-shrink: 0;
    overflow-x: auto;
  }}
  .brand {{
    display: flex;
    align-items: center;
    gap: 7px;
    font-weight: 700;
    font-size: 13px;
    white-space: nowrap;
    padding-right: 8px;
    border-right: 1px solid var(--border);
  }}
  .brand-tag {{
    background: var(--accent);
    color: #fff;
    font-family: var(--mono);
    font-size: 10.5px;
    font-weight: 800;
    padding: 2px 5px;
    border-radius: 2px;
  }}
  .cmd-group {{
    display: flex;
    align-items: center;
    gap: 5px;
    white-space: nowrap;
  }}
  input[type="text"], input[type="search"], select {{
    height: 27px;
    background: var(--bg);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 2px;
    padding: 0 8px;
    font-size: 12px;
    font-family: var(--sans);
    outline: none;
  }}
  input:focus, select:focus {{ border-color: var(--accent); }}
  .btn {{
    height: 27px;
    background: var(--bg);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 2px;
    padding: 0 9px;
    font-size: 11.5px;
    font-weight: 600;
    cursor: pointer;
    white-space: nowrap;
    display: inline-flex;
    align-items: center;
    gap: 5px;
  }}
  .btn:hover {{ background: var(--hover); }}
  .btn-accent {{
    background: var(--accent);
    color: #fff;
    border-color: var(--accent);
  }}
  .btn-accent:hover {{ filter: brightness(1.08); background: var(--accent); }}
  .spacer {{ flex: 1; }}
  .mono {{ font-family: var(--mono); }}

  /* Main Split Workbench */
  .workbench {{
    flex: 1;
    display: grid;
    grid-template-columns: 295px 1fr;
    min-height: 0;
  }}
  @media (max-width: 820px) {{
    .workbench {{ grid-template-columns: 1fr; }}
    .sidebar {{ display: none; }}
  }}

  /* Left File Explorer Sidebar */
  .sidebar {{
    background: var(--sidebar);
    border-right: 1px solid var(--border);
    display: flex;
    flex-direction: column;
    min-height: 0;
  }}
  .side-head {{
    padding: 8px;
    border-bottom: 1px solid var(--border);
    display: flex;
    gap: 5px;
  }}
  .side-head input {{ flex: 1; min-width: 0; }}
  .side-meta {{
    padding: 5px 10px;
    font-size: 11px;
    color: var(--muted);
    border-bottom: 1px solid var(--border);
    display: flex;
    justify-content: space-between;
  }}
  .file-list {{
    flex: 1;
    overflow-y: auto;
    font-family: var(--mono);
    font-size: 11.5px;
  }}
  .file-row {{
    display: grid;
    grid-template-columns: 18px 1fr auto;
    align-items: center;
    gap: 6px;
    padding: 4px 10px;
    border-bottom: 1px solid color-mix(in srgb, var(--border) 45%, transparent);
    cursor: pointer;
  }}
  .file-row:hover {{ background: var(--hover); }}
  .file-row.excluded {{ opacity: 0.35; text-decoration: line-through; }}
  .file-row.selected {{ background: var(--active); }}
  .file-path {{
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }}
  .file-tok {{ color: var(--muted); font-size: 11px; }}

  /* Center Pane + Tab Strip */
  .main-pane {{
    display: flex;
    flex-direction: column;
    min-width: 0;
    min-height: 0;
  }}
  .tab-strip {{
    height: 34px;
    background: var(--bar);
    border-bottom: 1px solid var(--border);
    display: flex;
    align-items: stretch;
    justify-content: space-between;
    padding-right: 10px;
    flex-shrink: 0;
  }}
  .tab-list {{ display: flex; }}
  .tab {{
    border: none;
    border-right: 1px solid var(--border);
    background: transparent;
    color: var(--muted);
    padding: 0 14px;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    position: relative;
  }}
  .tab:hover {{ color: var(--text); background: var(--hover); }}
  .tab.active {{
    color: var(--text);
    background: var(--bg);
  }}
  .tab.active::after {{
    content: "";
    position: absolute;
    left: 0; right: 0; top: 0;
    height: 2px;
    background: var(--accent);
  }}
  .tab-info {{
    display: flex;
    align-items: center;
    gap: 10px;
    font-size: 11.5px;
    color: var(--muted);
  }}

  .panel {{
    display: none;
    flex: 1;
    min-height: 0;
    position: relative;
  }}
  .panel.active {{ display: flex; flex-direction: column; }}

  /* Treemap Canvas + Live Tooltip */
  .canvas-host {{
    flex: 1;
    position: relative;
    min-height: 0;
    overflow: hidden;
  }}
  canvas {{ width: 100%; height: 100%; display: block; }}
  .tooltip {{
    position: fixed;
    pointer-events: none;
    z-index: 50;
    background: var(--bar);
    border: 1px solid var(--border);
    padding: 7px 10px;
    font-size: 11.5px;
    display: none;
    max-width: 340px;
  }}

  /* Split Flow Graph */
  .graph-split {{
    flex: 1;
    display: grid;
    grid-template-columns: 1fr 300px;
    min-height: 0;
  }}
  .inspector {{
    border-left: 1px solid var(--border);
    background: var(--sidebar);
    padding: 12px;
    overflow-y: auto;
  }}
  .sec-title {{
    font-size: 10.5px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--dim);
    margin: 12px 0 6px;
  }}
  .sec-title:first-child {{ margin-top: 0; }}
  .chip-row {{ display: flex; flex-wrap: wrap; gap: 4px; }}
  .chip {{
    font-family: var(--mono);
    font-size: 11px;
    padding: 2px 6px;
    border: 1px solid var(--border);
    background: var(--bg);
    color: var(--muted);
  }}

  /* Optimizer & Ignore Split */
  .opt-split {{
    flex: 1;
    display: grid;
    grid-template-columns: 1fr 380px;
    min-height: 0;
  }}
  @media (max-width: 980px) {{ .opt-split {{ grid-template-columns: 1fr; overflow-y: auto; }} }}
  .scroll-pane {{
    padding: 14px;
    overflow-y: auto;
  }}
  .rec-row {{
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent);
    background: var(--sidebar);
    padding: 10px 12px;
    margin-bottom: 8px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
  }}
  .rec-row.tip {{ border-left-color: var(--ok); }}
  pre.code {{
    margin: 0;
    padding: 10px;
    background: var(--bg);
    border: 1px solid var(--border);
    font-family: var(--mono);
    font-size: 11.5px;
    color: var(--text);
    overflow: auto;
    white-space: pre-wrap;
  }}
  textarea.map-area {{
    width: 100%;
    height: 260px;
    background: var(--bg);
    color: var(--text);
    border: 1px solid var(--border);
    padding: 10px;
    font-family: var(--mono);
    font-size: 11.5px;
    resize: vertical;
  }}

  /* Bottom VS Code Status Bar */
  footer {{
    height: 27px;
    background: var(--status-bg);
    border-top: 1px solid var(--border);
    padding: 0 10px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    font-family: var(--mono);
    font-size: 11px;
    color: var(--muted);
    flex-shrink: 0;
    overflow-x: auto;
    white-space: nowrap;
  }}
  .status-seg {{ display: flex; align-items: center; gap: 12px; }}
  .status-bar-track {{
    width: 90px;
    height: 6px;
    background: var(--bg);
    border: 1px solid var(--border);
    display: inline-block;
    vertical-align: middle;
  }}
  .status-bar-fill {{
    height: 100%;
    background: var(--accent);
    transition: width .2s ease;
  }}
  .status-bar-fill.ok {{ background: var(--ok); }}
  .status-bar-fill.danger {{ background: var(--danger); }}
  .ok-txt {{ color: var(--ok); font-weight: 700; }}
  .acc-txt {{ color: var(--accent); font-weight: 700; }}
</style>
</head>
<body>

<header>
  <div class="brand">
    <span class="brand-tag">XR</span>
    <span>RepoXRay</span>
    <span style="color:var(--dim)">/</span>
    <span class="mono" id="repoLabel">{title}</span>
  </div>

  <div class="cmd-group">
    <input type="file" id="folderPicker" webkitdirectory directory multiple style="display:none" />
    <button class="btn btn-accent" id="openFolderBtn" data-i18n="openFolder">Open Folder</button>
    <input type="text" id="ghInput" placeholder="owner/repo (e.g. psf/requests)" style="width:205px" />
    <button class="btn" id="scanGhBtn" data-i18n="scanGithub">Scan GitHub</button>
  </div>

  <div class="spacer"></div>

  <div class="cmd-group">
    <select id="modelSelect" title="LLM Model &amp; Context Window">
      <option value="200000|3.0">Claude Sonnet (200K · $3/1M)</option>
      <option value="200000|15.0">Claude Opus (200K · $15/1M)</option>
      <option value="128000|2.5">GPT-4o (128K · $2.5/1M)</option>
      <option value="1000000|1.25">Gemini Pro (1M · $1.25/1M)</option>
    </select>
    <select id="langSelect" title="Interface Language">
      <option value="auto">Auto</option>
      <option value="tr">Türkçe</option>
      <option value="en">English</option>
      <option value="de">Deutsch</option>
      <option value="es">Español</option>
      <option value="fr">Français</option>
      <option value="ja">日本語</option>
    </select>
    <button class="btn" id="themeBtn">Light</button>
  </div>
</header>

<div class="workbench">
  <aside class="sidebar">
    <div class="side-head">
      <input type="search" id="fileFilter" placeholder="Filter files..." />
      <button class="btn" id="resetBtn" data-i18n="reset">Reset</button>
    </div>
    <div class="side-meta">
      <span id="sideCount">0 files</span>
      <span id="sideExcluded" class="acc-txt"></span>
    </div>
    <div class="file-list" id="fileList"></div>
  </aside>

  <section class="main-pane">
    <div class="tab-strip">
      <div class="tab-list">
        <button class="tab active" data-tab="treemap" data-i18n="tabTreemap">Treemap (WizTree)</button>
        <button class="tab" data-tab="graph" data-i18n="tabGraph">Flow Graph</button>
        <button class="tab" data-tab="optimizer" data-i18n="tabOptimizer">Optimizer &amp; .ignore</button>
        <button class="tab" data-tab="ide" data-i18n="tabIde">AI IDE / MCP</button>
      </div>
      <div class="tab-info">
        <span id="scanStatus" class="mono"></span>
      </div>
    </div>

    <!-- PANEL 1: INTERACTIVE SQUARIFIED TREEMAP -->
    <div class="panel active" id="panel-treemap">
      <div class="canvas-host">
        <canvas id="treemapCanvas"></canvas>
      </div>
    </div>

    <!-- PANEL 2: LIVE FLOW GRAPH -->
    <div class="panel" id="panel-graph">
      <div class="graph-split">
        <div class="canvas-host">
          <canvas id="graphCanvas"></canvas>
        </div>
        <div class="inspector" id="inspector"></div>
      </div>
    </div>

    <!-- PANEL 3: TOKEN OPTIMIZER & AUTO IGNORE -->
    <div class="panel" id="panel-optimizer">
      <div class="opt-split">
        <div class="scroll-pane">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px">
            <span class="sec-title" style="margin:0" data-i18n="optTitle">Actionable Token Reduction Recommendations</span>
            <button class="btn btn-accent" id="applyAllBtn" data-i18n="applyAll">Simulate All</button>
          </div>
          <div id="recList"></div>

          <div class="sec-title" style="margin-top:16px" data-i18n="readingTitle">Recommended Reading Order</div>
          <div id="readingList"></div>
        </div>

        <div class="scroll-pane" style="border-left:1px solid var(--border);background:var(--sidebar)">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">
            <span class="sec-title" style="margin:0">.claudeignore / .cursorignore</span>
            <button class="btn btn-accent" id="copyIgnoreBtn" data-i18n="copy">Copy</button>
          </div>
          <pre class="code" id="ignoreBox" style="max-height:210px"></pre>

          <div style="display:flex;justify-content:space-between;align-items:center;margin:14px 0 8px">
            <span class="sec-title" style="margin:0" data-i18n="llmMapTitle">Compressed LLM Map</span>
            <div style="display:flex;gap:5px">
              <button class="btn" id="dlMapBtn">.md</button>
              <button class="btn btn-accent" id="copyMapBtn" data-i18n="copy">Copy</button>
            </div>
          </div>
          <textarea class="map-area" id="llmMapBox" readonly></textarea>
        </div>
      </div>
    </div>

    <!-- PANEL 4: AI IDE & MCP INTEGRATION -->
    <div class="panel" id="panel-ide">
      <div class="scroll-pane" style="max-width:920px">
        <div class="sec-title" data-i18n="ideIntro">Connect RepoXRay Directly to Your AI Coding IDE (Zero Dependencies)</div>
        <p style="color:var(--muted);margin:0 0 12px" data-i18n="ideDesc">
          Install once and let Claude Desktop, Cursor, Antigravity, Windsurf, or Claude Code call repoxray_llm_map and repoxray_token_audit natively via MCP.
        </p>

        <div class="sec-title">1. Install CLI + MCP Server</div>
        <pre class="code" id="cmdInstall">pip install git+https://github.com/XXXKILICXXX/repoxray.git</pre>

        <div class="sec-title">2. Claude Desktop / Cursor / Windsurf / Antigravity (mcp.json)</div>
        <div style="margin-bottom:6px"><button class="btn btn-accent" id="copyMcpBtn" data-i18n="copyMcp">Copy mcp.json</button></div>
        <pre class="code" id="mcpJsonBox">{{
  "mcpServers": {{
    "repoxray": {{
      "command": "repoxray",
      "args": ["--mcp"]
    }}
  }}
}}</pre>

        <div class="sec-title">3. Claude Code CLI</div>
        <pre class="code">claude mcp add repoxray -- repoxray --mcp</pre>

        <div class="sec-title">4. Copy-Paste Prompt for Any AI Agent</div>
        <div style="margin-bottom:6px"><button class="btn" id="copyPromptBtn" data-i18n="copyPrompt">Copy Prompt</button></div>
        <pre class="code" id="agentPromptBox">Install https://github.com/XXXKILICXXX/repoxray (zero dependencies), run `repoxray . --llm-map` to understand this repository with 90%+ fewer tokens, and generate `.claudeignore` from its heaviest non-code files.</pre>
      </div>
    </div>
  </section>
</div>

<footer>
  <div class="status-seg">
    <span id="stActive">0 tok</span>
    <span><span class="status-bar-track"><span class="status-bar-fill" id="stFill"></span></span> <span id="stPct">0%</span></span>
    <span id="stSaved" class="ok-txt"></span>
    <span id="stCost"></span>
  </div>
  <div class="status-seg">
    <span id="stMap" class="ok-txt"></span>
    <button class="btn" style="height:20px;font-size:10.5px" id="stCopyMap" data-i18n="copyMap">Copy LLM Map</button>
    <button class="btn" style="height:20px;font-size:10.5px" id="stCopyIgnore">Copy .ignore</button>
  </div>
</footer>

<div class="tooltip" id="tooltip"></div>

<script>
let REPORT = {data_json};

// --- 6-Language Auto-i18n ---
const I18N = {{
  en: {{
    openFolder: "Open Folder",
    scanGithub: "Scan GitHub",
    reset: "Reset",
    tabTreemap: "Treemap (WizTree)",
    tabGraph: "Flow Graph",
    tabOptimizer: "Optimizer & .ignore",
    tabIde: "AI IDE / MCP",
    optTitle: "Actionable Token Reduction Recommendations",
    applyAll: "Simulate All",
    readingTitle: "Recommended Reading Order",
    llmMapTitle: "Compressed LLM Map",
    copy: "Copy",
    copied: "Copied",
    copyMap: "Copy LLM Map",
    copyMcp: "Copy mcp.json",
    copyPrompt: "Copy Prompt",
    ideIntro: "Connect RepoXRay Directly to Your AI Coding IDE (Zero Dependencies)",
    ideDesc: "Install once and let Claude Desktop, Cursor, Antigravity, Windsurf, or Claude Code call repoxray_llm_map and repoxray_token_audit natively via MCP.",
    clickExclude: "Click block to exclude/include from AI context",
    scanning: "Scanning...",
    simulate: "Simulate",
    files: "files",
    excluded: "excluded",
    saved: "Saved",
    session50: "50-turn",
    noRecs: "Context looks lean. Use Compressed LLM Map for new sessions.",
  }},
  tr: {{
    openFolder: "Klasör Seç",
    scanGithub: "GitHub Tara",
    reset: "Sıfırla",
    tabTreemap: "Treemap (WizTree)",
    tabGraph: "Bağımlılık Akışı",
    tabOptimizer: "Optimizasyon & .ignore",
    tabIde: "AI IDE / MCP",
    optTitle: "Token Azaltma Tavsiyeleri",
    applyAll: "Tümünü Simüle Et",
    readingTitle: "Önerilen Okuma Sırası",
    llmMapTitle: "Sıkıştırılmış LLM Haritası",
    copy: "Kopyala",
    copied: "Kopyalandı",
    copyMap: "LLM Haritasını Kopyala",
    copyMcp: "mcp.json Kopyala",
    copyPrompt: "Promptu Kopyala",
    ideIntro: "RepoXRay'i Yapay Zeka IDE'lerine Doğrudan Bağla (0 Bağımlılık)",
    ideDesc: "Tek komutla kur; Claude Desktop, Cursor, Antigravity, Windsurf veya Claude Code doğrudan repoxray_llm_map ve repoxray_token_audit MCP araçlarını kullansın.",
    clickExclude: "Bağlamdan çıkarmak/eklemek için bloğa tıkla",
    scanning: "Taranıyor...",
    simulate: "Simüle Et",
    files: "dosya",
    excluded: "hariç",
    saved: "Tasarruf",
    session50: "50-tur",
    noRecs: "Bağlam gayet temiz. Yeni sohbetlerde Sıkıştırılmış LLM Haritasını kullan.",
  }},
  de: {{
    openFolder: "Ordner öffnen",
    scanGithub: "GitHub scannen",
    reset: "Zurücksetzen",
    tabTreemap: "Treemap (WizTree)",
    tabGraph: "Abhängigkeiten",
    tabOptimizer: "Optimierer & .ignore",
    tabIde: "AI IDE / MCP",
    optTitle: "Empfehlungen zur Token-Reduktion",
    applyAll: "Alle simulieren",
    readingTitle: "Empfohlene Lesereihenfolge",
    llmMapTitle: "Komprimierte LLM-Karte",
    copy: "Kopieren",
    copied: "Kopiert",
    copyMap: "LLM-Karte kopieren",
    copyMcp: "mcp.json kopieren",
    copyPrompt: "Prompt kopieren",
    ideIntro: "RepoXRay direkt mit deiner AI-IDE verbinden (0 Abhängigkeiten)",
    ideDesc: "Einmal installieren und Claude Desktop, Cursor, Antigravity, Windsurf oder Claude Code nativ über MCP verbinden.",
    clickExclude: "Klicken zum Ausschließen/Einbeziehen",
    scanning: "Scanne...",
    simulate: "Simulieren",
    files: "Dateien",
    excluded: "ausgeschlossen",
    saved: "Gespart",
    session50: "50-Runden",
    noRecs: "Kontext ist kompakt. Nutze die LLM-Karte für neue Chats.",
  }},
  es: {{
    openFolder: "Abrir carpeta",
    scanGithub: "Escanear GitHub",
    reset: "Reiniciar",
    tabTreemap: "Treemap (WizTree)",
    tabGraph: "Grafo de flujo",
    tabOptimizer: "Optimizador & .ignore",
    tabIde: "AI IDE / MCP",
    optTitle: "Recomendaciones para reducir tokens",
    applyAll: "Simular todo",
    readingTitle: "Orden de lectura recomendado",
    llmMapTitle: "Mapa LLM comprimido",
    copy: "Copiar",
    copied: "Copiado",
    copyMap: "Copiar Mapa LLM",
    copyMcp: "Copiar mcp.json",
    copyPrompt: "Copiar Prompt",
    ideIntro: "Conecta RepoXRay directamente a tu IDE de IA (0 dependencias)",
    ideDesc: "Instala una vez y conecta Claude Desktop, Cursor, Antigravity, Windsurf o Claude Code vía MCP.",
    clickExclude: "Haz clic en el bloque para excluir/incluir",
    scanning: "Escaneando...",
    simulate: "Simular",
    files: "archivos",
    excluded: "excluidos",
    saved: "Ahorro",
    session50: "50 turnos",
    noRecs: "Contexto ligero. Usa el Mapa LLM comprimido en nuevos chats.",
  }},
  fr: {{
    openFolder: "Ouvrir dossier",
    scanGithub: "Scanner GitHub",
    reset: "Réinitialiser",
    tabTreemap: "Treemap (WizTree)",
    tabGraph: "Graphe de flux",
    tabOptimizer: "Optimiseur & .ignore",
    tabIde: "AI IDE / MCP",
    optTitle: "Recommandations de réduction de tokens",
    applyAll: "Tout simuler",
    readingTitle: "Ordre de lecture recommandé",
    llmMapTitle: "Carte LLM compressée",
    copy: "Copier",
    copied: "Copié",
    copyMap: "Copier Carte LLM",
    copyMcp: "Copier mcp.json",
    copyPrompt: "Copier Prompt",
    ideIntro: "Connectez RepoXRay à votre IDE IA (0 dépendance)",
    ideDesc: "Installez une fois pour connecter Claude Desktop, Cursor, Antigravity, Windsurf ou Claude Code via MCP.",
    clickExclude: "Cliquez sur un bloc pour exclure/inclure",
    scanning: "Analyse...",
    simulate: "Simuler",
    files: "fichiers",
    excluded: "exclus",
    saved: "Économisé",
    session50: "50 tours",
    noRecs: "Contexte léger. Utilisez la Carte LLM compressée.",
  }},
  ja: {{
    openFolder: "フォルダを開く",
    scanGithub: "GitHubをスキャン",
    reset: "リセット",
    tabTreemap: "ツリーマップ",
    tabGraph: "依存グラフ",
    tabOptimizer: "最適化 & .ignore",
    tabIde: "AI IDE / MCP",
    optTitle: "トークン削減の提案",
    applyAll: "すべてシミュレート",
    readingTitle: "推奨リーディング順",
    llmMapTitle: "圧縮LLMマップ",
    copy: "コピー",
    copied: "完了",
    copyMap: "LLMマップをコピー",
    copyMcp: "mcp.jsonをコピー",
    copyPrompt: "プロンプトをコピー",
    ideIntro: "RepoXRayをAI IDEに直接接続（依存関係ゼロ）",
    ideDesc: "Claude Desktop、Cursor、Antigravity、Windsurf、Claude CodeからMCP経由で利用できます。",
    clickExclude: "ブロックをクリックして除外/含める",
    scanning: "スキャン中...",
    simulate: "シミュレート",
    files: "ファイル",
    excluded: "除外",
    saved: "削減",
    session50: "50ターン",
    noRecs: "コンテキストは最適化されています。",
  }},
}};

function resolveLang(pref) {{
  if (pref && pref !== "auto" && I18N[pref]) return pref;
  const nav = (navigator.language || "en").slice(0, 2).toLowerCase();
  return I18N[nav] ? nav : "en";
}}
let LANG = resolveLang(localStorage.getItem("repoxray_lang") || "auto");
const langSelect = document.getElementById("langSelect");
langSelect.value = localStorage.getItem("repoxray_lang") || "auto";
function T(key) {{ return (I18N[LANG] && I18N[LANG][key]) || I18N.en[key] || key; }}
function applyI18n() {{
  document.documentElement.lang = LANG;
  document.querySelectorAll("[data-i18n]").forEach(el => {{
    el.textContent = T(el.dataset.i18n);
  }});
  renderAll();
}}
langSelect.addEventListener("change", () => {{
  localStorage.setItem("repoxray_lang", langSelect.value);
  LANG = resolveLang(langSelect.value);
  applyI18n();
}});

// --- Theme ---
const themeBtn = document.getElementById("themeBtn");
themeBtn.addEventListener("click", () => {{
  const root = document.documentElement;
  const next = root.dataset.theme === "dark" ? "light" : "dark";
  root.dataset.theme = next;
  themeBtn.textContent = next === "dark" ? "Light" : "Dark";
  drawTreemap();
}});

// --- Tabs ---
let activeTab = "treemap";
document.querySelectorAll(".tab").forEach(btn => {{
  btn.addEventListener("click", () => {{
    activeTab = btn.dataset.tab;
    document.querySelectorAll(".tab").forEach(b => b.classList.remove("active"));
    document.querySelectorAll(".panel").forEach(p => p.classList.remove("active"));
    btn.classList.add("active");
    document.getElementById("panel-" + activeTab).classList.add("active");
    if (activeTab === "treemap") drawTreemap();
    if (activeTab === "graph") resizeGraph();
  }});
}});

// --- Language Colors (Muted Technical Palette, Zero Neon Slop) ---
const LANG_COLORS = {{
  Python: "#3b82f6",
  TypeScript: "#6366f1",
  JavaScript: "#ca8a04",
  Go: "#0d9488",
  Rust: "#c2410c",
  Java: "#b91c1c",
  "C#": "#7c3aed",
  "C++": "#be185d",
  C: "#9333ea",
  HTML: "#e85d2a",
  CSS: "#0284c7",
  Markdown: "#16a34a",
  JSON: "#64748b",
  YAML: "#64748b",
  TOML: "#64748b",
}};
function langColor(l) {{ return LANG_COLORS[l] || "#52525b"; }}
function fmt(n) {{ return Number(n || 0).toLocaleString("en-US"); }}

// --- State ---
const excluded = new Set();
let fileQuery = "";
let selectedId = null;

function getModel() {{
  const [limit, price] = document.getElementById("modelSelect").value.split("|").map(Number);
  return {{ limit, price }};
}}

function buildIgnoreText() {{
  const items = new Set([...(REPORT.suggested_ignore || []), ...excluded]);
  return [
    "# Auto-generated by RepoXRay",
    "node_modules/",
    "dist/",
    "build/",
    "*.lock",
    ...[...items].sort(),
  ].join("\\n");
}}

// --- Browser-Native Local Folder Scanner (100% client-side, private) ---
const EXT_LANG = {{
  py: "Python", js: "JavaScript", jsx: "JavaScript", mjs: "JavaScript",
  ts: "TypeScript", tsx: "TypeScript", go: "Go", rs: "Rust", java: "Java",
  cs: "C#", cpp: "C++", c: "C", h: "C/C++", rb: "Ruby", php: "PHP",
  html: "HTML", css: "CSS", scss: "CSS", json: "JSON", yml: "YAML",
  yaml: "YAML", toml: "TOML", md: "Markdown", sql: "SQL", sh: "Shell",
}};
const SKIP_PARTS = new Set([".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build", "target", ".next"]);

function buildClientReport(repoName, items) {{
  const totalTok = items.reduce((s, x) => s + x.tokens, 0);
  const totalLines = items.reduce((s, x) => s + x.lines, 0);
  const folderMap = new Map();
  const nodes = items.map(it => {{
    const folder = it.id.includes("/") ? it.id.split("/")[0] : "(root)";
    folderMap.set(folder, (folderMap.get(folder) || 0) + it.tokens);
    return {{
      id: it.id,
      label: it.id.split("/").pop(),
      folder,
      language: it.language,
      lines: it.lines,
      tokens: it.tokens,
      token_share: totalTok ? Number(((it.tokens / totalTok) * 100).toFixed(2)) : 0,
      classes: it.classes || [],
      functions: it.functions || [],
      imports: [],
      in_degree: 0,
      out_degree: 0,
      is_entrypoint: /(^|\\/)(main|app|cli|server|index)\\.[a-z]+$/i.test(it.id),
    }};
  }});

  const folders = [...folderMap.entries()]
    .sort((a, b) => b[1] - a[1])
    .map(([name, tokens]) => ({{ name, tokens, share: totalTok ? Number(((tokens / totalTok) * 100).toFixed(1)) : 0 }}));

  const nonCode = nodes.filter(n => ["HTML", "JSON", "YAML", "Markdown", "CSS"].includes(n.language) && n.tokens >= 800);
  const recs = [];
  const suggestedIgnore = nonCode.map(n => n.id);
  if (nonCode.length) {{
    const tok = nonCode.reduce((a, b) => a + b.tokens, 0);
    recs.push({{
      severity: "high",
      title: `Exclude ${{nonCode.length}} heavy static/generated file(s)`,
      saving_tokens: tok,
      saving_pct: totalTok ? Number(((tok / totalTok) * 100).toFixed(1)) : 0,
      detail: `Top: ${{nonCode.slice(0, 3).map(x => x.id).join(", ")}}`,
      targets: nonCode.map(x => x.id),
    }});
  }}
  const heavy = nodes.filter(n => n.tokens >= 3500).sort((a, b) => b.tokens - a.tokens);
  if (heavy.length) {{
    recs.push({{
      severity: "medium",
      title: `Oversized file: ${{heavy[0].id}} (~${{fmt(heavy[0].tokens)}} tok)`,
      saving_tokens: Math.round(heavy[0].tokens * 0.6),
      saving_pct: Number((heavy[0].token_share * 0.6).toFixed(1)),
      detail: "Read specific line ranges or split into smaller modules.",
      targets: [heavy[0].id],
    }});
  }}

  const mapLines = [
    `# RepoXRay Compressed Map: ${{repoName}}`,
    `Files: ${{nodes.length}} | Full repo: ~${{fmt(totalTok)}} tokens`,
    "",
    "## Modules",
    ...nodes.sort((a, b) => b.tokens - a.tokens).slice(0, 120).map(n => `- \\`${{n.id}}\\` (${{n.language}}, ~${{n.tokens}} tok)`),
  ];
  const llmMap = mapLines.join("\\n") + "\\n";
  const llmTok = Math.max(1, Math.round(llmMap.length / 3.8));
  const compPct = totalTok ? Math.max(0, Number(((1 - llmTok / totalTok) * 100).toFixed(1))) : 0;

  return {{
    repo_name: repoName,
    summary: {{
      total_files: nodes.length,
      total_lines: totalLines,
      total_tokens: totalTok,
      total_edges: 0,
      llm_map_tokens: llmTok,
      compression_pct: compPct,
    }},
    folders,
    reading_order: nodes.filter(n => n.is_entrypoint || n.id.toLowerCase() === "readme.md").slice(0, 6).map((n, i) => ({{
      step: i + 1, path: n.id, tokens: n.tokens, reason: n.is_entrypoint ? "Entrypoint" : "Overview",
    }})),
    recommendations: recs,
    suggested_ignore: suggestedIgnore,
    nodes,
    edges: [],
    llm_map: llmMap,
  }};
}}

document.getElementById("openFolderBtn").addEventListener("click", () => {{
  document.getElementById("folderPicker").click();
}});
document.getElementById("folderPicker").addEventListener("change", async (e) => {{
  const files = [...(e.target.files || [])];
  if (!files.length) return;
  document.getElementById("scanStatus").textContent = T("scanning");
  const rootName = (files[0].webkitRelativePath || "local-project").split("/")[0];
  const items = [];
  for (const f of files) {{
    if (items.length >= 600) break;
    const relFull = f.webkitRelativePath || f.name;
    const parts = relFull.split("/");
    if (parts.some(p => SKIP_PARTS.has(p))) continue;
    const rel = parts.length > 1 ? parts.slice(1).join("/") : relFull;
    const ext = rel.split(".").pop().toLowerCase();
    const lang = EXT_LANG[ext];
    if (!lang || f.size > 512 * 1024) continue;
    const text = await f.text();
    items.push({{
      id: rel,
      language: lang,
      lines: text.split("\\n").length,
      tokens: Math.max(1, Math.round(text.length / 3.8)),
    }});
  }}
  REPORT = buildClientReport(rootName, items);
  excluded.clear();
  rebuildGraphData();
  renderAll();
  document.getElementById("scanStatus").textContent = `Local: ${{items.length}} ${{T("files")}}`;
}});

// --- Live Public GitHub Repo Scanner (Zero Install!) ---
async function scanGitHubRepo() {{
  let raw = document.getElementById("ghInput").value.trim();
  if (!raw) return;
  raw = raw.replace(/^https?:\\/\\/github\\.com\\//i, "").replace(/\\.git$/i, "").replace(/\\/+$/, "");
  const parts = raw.split("/");
  if (parts.length < 2) return;
  const slug = `${{parts[0]}}/${{parts[1]}}`;
  document.getElementById("scanStatus").textContent = `${{T("scanning")}} ${{slug}}`;
  try {{
    const metaResp = await fetch(`https://api.github.com/repos/${{slug}}`);
    if (!metaResp.ok) throw new Error(`HTTP ${{metaResp.status}}`);
    const meta = await metaResp.json();
    const branch = meta.default_branch || "main";
    const treeResp = await fetch(`https://api.github.com/repos/${{slug}}/git/trees/${{branch}}?recursive=1`);
    if (!treeResp.ok) throw new Error(`HTTP ${{treeResp.status}}`);
    const tree = await treeResp.json();
    const items = [];
    for (const entry of (tree.tree || [])) {{
      if (entry.type !== "blob" || items.length >= 700) continue;
      const p = entry.path || "";
      if (p.split("/").some(seg => SKIP_PARTS.has(seg))) continue;
      const ext = p.split(".").pop().toLowerCase();
      const lang = EXT_LANG[ext];
      if (!lang || (entry.size || 0) > 512 * 1024) continue;
      const sz = entry.size || 0;
      items.push({{
        id: p,
        language: lang,
        lines: Math.max(1, Math.round(sz / 38)),
        tokens: Math.max(1, Math.round(sz / 3.8)),
      }});
    }}
    REPORT = buildClientReport(slug, items);
    excluded.clear();
    rebuildGraphData();
    renderAll();
    document.getElementById("scanStatus").textContent = `GitHub: ${{slug}} (${{items.length}} ${{T("files")}})`;
  }} catch (err) {{
    document.getElementById("scanStatus").textContent = `Error: ${{err.message}}`;
  }}
}}
document.getElementById("scanGhBtn").addEventListener("click", scanGitHubRepo);
document.getElementById("ghInput").addEventListener("keydown", e => {{ if (e.key === "Enter") scanGitHubRepo(); }});

// --- Squarified Treemap Layout (WizTree Style) ---
const tmCanvas = document.getElementById("treemapCanvas");
const tmCtx = tmCanvas.getContext("2d");
let tmRects = [];
let tmHover = null;

function layoutTreemap(items, x, y, w, h) {{
  const out = [];
  if (!items.length || w <= 2 || h <= 2) return out;
  const total = items.reduce((s, it) => s + it.val, 0);
  if (total <= 0) return out;

  function recurse(list, rx, ry, rw, rh, sum) {{
    if (!list.length || rw <= 1 || rh <= 1) return;
    if (list.length === 1) {{
      out.push({{ item: list[0], x: rx, y: ry, w: rw, h: rh }});
      return;
    }}
    const horiz = rw >= rh;
    let acc = 0, split = 1;
    const half = sum / 2;
    for (let i = 0; i < list.length - 1; i++) {{
      acc += list[i].val;
      if (acc >= half) {{ split = i + 1; break; }}
      split = i + 1;
    }}
    const left = list.slice(0, split);
    const right = list.slice(split);
    const leftSum = left.reduce((s, it) => s + it.val, 0);
    const ratio = leftSum / sum;
    if (horiz) {{
      const lw = rw * ratio;
      recurse(left, rx, ry, lw, rh, leftSum);
      recurse(right, rx + lw, ry, rw - lw, rh, sum - leftSum);
    }} else {{
      const lh = rh * ratio;
      recurse(left, rx, ry, rw, lh, leftSum);
      recurse(right, rx, ry + lh, rw, rh - lh, sum - leftSum);
    }}
  }}
  recurse(items, x, y, w, h, total);
  return out;
}}

function drawTreemap() {{
  const host = tmCanvas.parentElement;
  const rect = host.getBoundingClientRect();
  if (rect.width <= 0 || rect.height <= 0) return;
  const dpr = window.devicePixelRatio || 1;
  tmCanvas.width = Math.floor(rect.width * dpr);
  tmCanvas.height = Math.floor(rect.height * dpr);
  tmCtx.setTransform(dpr, 0, 0, dpr, 0, 0);

  const visible = REPORT.nodes
    .filter(n => !fileQuery || n.id.toLowerCase().includes(fileQuery))
    .map(n => ({{ ...n, val: excluded.has(n.id) ? Math.max(1, n.tokens * 0.08) : Math.max(1, n.tokens) }}))
    .sort((a, b) => b.val - a.val);

  tmRects = layoutTreemap(visible, 2, 2, rect.width - 4, rect.height - 4);
  const cs = getComputedStyle(document.documentElement);
  const bg = cs.getPropertyValue("--bg").trim();
  tmCtx.fillStyle = bg;
  tmCtx.fillRect(0, 0, rect.width, rect.height);

  for (const r of tmRects) {{
    const isEx = excluded.has(r.item.id);
    const isHov = tmHover && tmHover.item.id === r.item.id;
    const pad = 1.5;
    const rx = r.x + pad, ry = r.y + pad, rw = Math.max(0, r.w - pad * 2), rh = Math.max(0, r.h - pad * 2);
    if (rw < 1 || rh < 1) continue;

    tmCtx.globalAlpha = isEx ? 0.16 : (isHov ? 1.0 : 0.86);
    tmCtx.fillStyle = langColor(r.item.language);
    tmCtx.fillRect(rx, ry, rw, rh);

    if (isHov || selectedId === r.item.id) {{
      tmCtx.globalAlpha = 1;
      tmCtx.strokeStyle = "#ffffff";
      tmCtx.lineWidth = 2;
      tmCtx.strokeRect(rx + 1, ry + 1, Math.max(0, rw - 2), Math.max(0, rh - 2));
    }}

    if (rw > 56 && rh > 22) {{
      tmCtx.globalAlpha = isEx ? 0.5 : 0.96;
      tmCtx.fillStyle = "#ffffff";
      tmCtx.font = "600 11px ui-monospace, Consolas, monospace";
      const maxChars = Math.max(4, Math.floor((rw - 10) / 6.8));
      const lbl = r.item.label.length > maxChars ? r.item.label.slice(0, maxChars - 1) + "…" : r.item.label;
      tmCtx.fillText(lbl, rx + 5, ry + 15);
      if (rh > 36 && rw > 70) {{
        tmCtx.font = "10px ui-monospace, Consolas, monospace";
        tmCtx.fillStyle = "rgba(255,255,255,0.82)";
        tmCtx.fillText(`~${{fmt(r.item.tokens)}} tok (${{r.item.token_share}}%)`, rx + 5, ry + 29);
      }}
    }}
  }}
  tmCtx.globalAlpha = 1;
}}

const tooltip = document.getElementById("tooltip");
tmCanvas.addEventListener("mousemove", e => {{
  const rect = tmCanvas.getBoundingClientRect();
  const mx = e.clientX - rect.left, my = e.clientY - rect.top;
  const hit = tmRects.find(r => mx >= r.x && mx <= r.x + r.w && my >= r.y && my <= r.y + r.h) || null;
  if (hit !== tmHover) {{
    tmHover = hit;
    drawTreemap();
  }}
  if (hit) {{
    tooltip.style.display = "block";
    tooltip.style.left = Math.min(window.innerWidth - 350, e.clientX + 14) + "px";
    tooltip.style.top = Math.min(window.innerHeight - 90, e.clientY + 14) + "px";
    tooltip.innerHTML = `
      <div class="mono" style="font-weight:700">${{hit.item.id}}</div>
      <div style="color:var(--muted);margin-top:2px">${{hit.item.language}} · ${{fmt(hit.item.lines)}}L · <b>~${{fmt(hit.item.tokens)}} tok</b> (${{hit.item.token_share}}%)</div>
      <div style="color:var(--accent);font-size:10.5px;margin-top:3px">${{T("clickExclude")}}</div>
    `;
  }} else {{
    tooltip.style.display = "none";
  }}
}});
tmCanvas.addEventListener("mouseleave", () => {{
  tmHover = null; tooltip.style.display = "none"; drawTreemap();
}});
tmCanvas.addEventListener("click", () => {{
  if (!tmHover) return;
  const id = tmHover.item.id;
  if (excluded.has(id)) excluded.delete(id); else excluded.add(id);
  selectedId = id;
  renderAll();
}});

// --- Render Sidebar, Status Bar, Optimizer ---
function renderAll() {{
  document.getElementById("repoLabel").textContent = REPORT.repo_name;
  const s = REPORT.summary;
  const activeNodes = REPORT.nodes.filter(n => !excluded.has(n.id));
  const activeTok = activeNodes.reduce((a, b) => a + b.tokens, 0);
  const savedTok = s.total_tokens - activeTok;
  const {{ limit, price }} = getModel();
  const pct = Math.min(100, (activeTok / limit) * 100);
  const cost50 = ((activeTok / 1_000_000) * price) * 50;

  // Sidebar file list
  const filtered = REPORT.nodes
    .filter(n => !fileQuery || n.id.toLowerCase().includes(fileQuery) || n.language.toLowerCase().includes(fileQuery))
    .sort((a, b) => b.tokens - a.tokens);

  document.getElementById("sideCount").textContent = `${{filtered.length}} ${{T("files")}}`;
  document.getElementById("sideExcluded").textContent = excluded.size ? `${{excluded.size}} ${{T("excluded")}}` : "";
  document.getElementById("fileList").innerHTML = filtered.map(n => {{
    const ex = excluded.has(n.id);
    return `
      <div class="file-row ${{ex ? "excluded" : ""}} ${{selectedId === n.id ? "selected" : ""}}" data-id="${{n.id}}">
        <input type="checkbox" class="f-chk" data-id="${{n.id}}" ${{ex ? "" : "checked"}} />
        <span class="file-path" title="${{n.id}}">${{n.id}}</span>
        <span class="file-tok">${{fmt(n.tokens)}}</span>
      </div>
    `;
  }}).join("");

  // Optimizer
  const recs = REPORT.recommendations || [];
  document.getElementById("recList").innerHTML = recs.length ? recs.map((r, i) => `
    <div class="rec-row ${{r.severity === "tip" ? "tip" : ""}}">
      <div>
        <div style="font-weight:700">${{r.title}} <span class="ok-txt mono">(-${{fmt(r.saving_tokens)}} tok / -${{r.saving_pct}}%)</span></div>
        <div style="color:var(--muted);font-size:11.5px;margin-top:2px">${{r.detail}}</div>
      </div>
      ${{r.targets && r.targets.length ? `<button class="btn" data-rec="${{i}}">${{T("simulate")}}</button>` : ""}}
    </div>
  `).join("") : `<div style="color:var(--muted)">${{T("noRecs")}}</div>`;

  document.getElementById("readingList").innerHTML = (REPORT.reading_order || []).map(r => `
    <div class="rec-row tip" style="border-left-color:var(--border)">
      <div class="mono">${{r.step}}. <b>${{r.path}}</b> <span style="color:var(--muted)">— ${{r.reason}}</span></div>
      <span class="mono" style="color:var(--muted)">~${{fmt(r.tokens)}} tok</span>
    </div>
  `).join("");

  document.getElementById("ignoreBox").textContent = buildIgnoreText();
  document.getElementById("llmMapBox").value = REPORT.llm_map || "";

  // Status Bar
  document.getElementById("stActive").textContent = `${{fmt(activeTok)}} / ${{fmt(limit)}} tok`;
  document.getElementById("stPct").textContent = `${{pct.toFixed(1)}}%`;
  const fill = document.getElementById("stFill");
  fill.style.width = `${{Math.max(2, pct)}}%`;
  fill.className = "status-bar-fill" + (pct > 75 ? " danger" : pct < 25 ? " ok" : "");
  document.getElementById("stSaved").textContent = savedTok > 0 ? `${{T("saved")}}: -${{fmt(savedTok)}} tok` : "";
  document.getElementById("stCost").textContent = `${{T("session50")}}: $${{cost50.toFixed(2)}}`;
  document.getElementById("stMap").textContent = `LLM Map: ~${{fmt(s.llm_map_tokens)}} tok (-${{s.compression_pct}}%)`;

  if (activeTab === "treemap") drawTreemap();
}}

document.getElementById("fileList").addEventListener("change", e => {{
  if (!e.target.classList.contains("f-chk")) return;
  const id = e.target.dataset.id;
  if (e.target.checked) excluded.delete(id); else excluded.add(id);
  renderAll();
}});
document.getElementById("fileList").addEventListener("click", e => {{
  if (e.target.classList.contains("f-chk")) return;
  const row = e.target.closest(".file-row");
  if (!row) return;
  selectedId = row.dataset.id;
  renderAll();
}});
document.getElementById("fileFilter").addEventListener("input", e => {{
  fileQuery = e.target.value.trim().toLowerCase();
  renderAll();
}});
document.getElementById("resetBtn").addEventListener("click", () => {{
  excluded.clear(); fileQuery = ""; document.getElementById("fileFilter").value = ""; renderAll();
}});
document.getElementById("modelSelect").addEventListener("change", renderAll);
document.getElementById("recList").addEventListener("click", e => {{
  const btn = e.target.closest("[data-rec]");
  if (!btn) return;
  const rec = (REPORT.recommendations || [])[Number(btn.dataset.rec)];
  if (rec && rec.targets) {{ rec.targets.forEach(t => excluded.add(t)); renderAll(); }}
}});
document.getElementById("applyAllBtn").addEventListener("click", () => {{
  (REPORT.recommendations || []).forEach(r => (r.targets || []).forEach(t => excluded.add(t)));
  renderAll();
}});

// Copy helpers
async function doCopy(text, btn) {{
  const old = btn.textContent;
  try {{ await navigator.clipboard.writeText(text); }}
  catch {{
    const ta = document.createElement("textarea"); ta.value = text;
    document.body.appendChild(ta); ta.select(); document.execCommand("copy"); ta.remove();
  }}
  btn.textContent = T("copied");
  setTimeout(() => (btn.textContent = old), 1200);
}}
document.getElementById("copyIgnoreBtn").addEventListener("click", e => doCopy(buildIgnoreText(), e.target));
document.getElementById("stCopyIgnore").addEventListener("click", e => doCopy(buildIgnoreText(), e.target));
document.getElementById("copyMapBtn").addEventListener("click", e => doCopy(REPORT.llm_map || "", e.target));
document.getElementById("stCopyMap").addEventListener("click", e => doCopy(REPORT.llm_map || "", e.target));
document.getElementById("copyMcpBtn").addEventListener("click", e => doCopy(document.getElementById("mcpJsonBox").textContent, e.target));
document.getElementById("copyPromptBtn").addEventListener("click", e => doCopy(document.getElementById("agentPromptBox").textContent, e.target));
document.getElementById("dlMapBtn").addEventListener("click", () => {{
  const blob = new Blob([REPORT.llm_map || ""], {{ type: "text/markdown;charset=utf-8" }});
  const a = document.createElement("a"); a.href = URL.createObjectURL(blob);
  a.download = `${{REPORT.repo_name.replace(/[^a-z0-9_-]/gi, "-")}}-llm-map.md`; a.click();
}});

// --- Live Flow Graph ---
const gCanvas = document.getElementById("graphCanvas");
const gCtx = gCanvas.getContext("2d");
let gNodes = [], gEdges = [], gSel = null, gHov = null, gDrag = null, gPan = false;
let gLast = {{ x: 0, y: 0 }}, gCam = {{ x: 0, y: 0, zoom: 1 }}, gSteps = 180;

function rebuildGraphData() {{
  const byId = new Map();
  gNodes = REPORT.nodes.slice(0, 120).map((n, i) => {{
    const a = (i / Math.max(1, Math.min(120, REPORT.nodes.length))) * Math.PI * 2;
    const r = 140 + (i % 4) * 52;
    const obj = {{ ...n, x: Math.cos(a) * r, y: Math.sin(a) * r, vx: 0, vy: 0, w: Math.max(115, Math.min(190, n.label.length * 7.2 + 40)), h: 38 }};
    byId.set(n.id, obj);
    return obj;
  }});
  gEdges = (REPORT.edges || [])
    .map((e, i) => ({{ source: byId.get(e.source), target: byId.get(e.target), phase: (i * 0.17) % 1 }}))
    .filter(e => e.source && e.target);
  gSel = gNodes[0] || null;
  gSteps = 180;
  renderInspector(gSel);
}}

function renderInspector(n) {{
  const el = document.getElementById("inspector");
  if (!n) {{ el.innerHTML = ""; return; }}
  const inc = gEdges.filter(e => e.target === n).map(e => e.source.id);
  const out = gEdges.filter(e => e.source === n).map(e => e.target.id);
  const chips = arr => arr.length ? `<div class="chip-row">${{arr.map(x => `<span class="chip">${{x}}</span>`).join("")}}</div>` : `<div style="color:var(--dim)">—</div>`;
  el.innerHTML = `
    <div class="sec-title">Module</div>
    <div class="mono" style="font-weight:700;color:var(--accent);word-break:break-all">${{n.id}}</div>
    <div style="color:var(--muted);margin:4px 0 8px">${{n.language}} · ${{fmt(n.lines)}}L · ~${{fmt(n.tokens)}} tok (${{n.token_share}}%)</div>
    <div class="sec-title">Imported By (${{inc.length}})</div>${{chips(inc)}}
    <div class="sec-title">Imports (${{out.length}})</div>${{chips(out)}}
    <div class="sec-title">Classes (${{(n.classes || []).length}})</div>${{chips((n.classes || []).slice(0, 15))}}
    <div class="sec-title">Functions (${{(n.functions || []).length}})</div>${{chips((n.functions || []).slice(0, 18))}}
  `;
}}

function resizeGraph() {{
  const r = gCanvas.parentElement.getBoundingClientRect();
  if (r.width <= 0 || r.height <= 0) return;
  const dpr = window.devicePixelRatio || 1;
  gCanvas.width = Math.floor(r.width * dpr);
  gCanvas.height = Math.floor(r.height * dpr);
  gCtx.setTransform(dpr, 0, 0, dpr, 0, 0);
}}

function gWorld(sx, sy) {{
  const r = gCanvas.getBoundingClientRect();
  return {{ x: (sx - r.width / 2 - gCam.x) / gCam.zoom, y: (sy - r.height / 2 - gCam.y) / gCam.zoom }};
}}
function gHit(wx, wy) {{
  for (let i = gNodes.length - 1; i >= 0; i--) {{
    const n = gNodes[i];
    if (wx >= n.x - n.w / 2 && wx <= n.x + n.w / 2 && wy >= n.y - n.h / 2 && wy <= n.y + n.h / 2) return n;
  }}
  return null;
}}
gCanvas.addEventListener("mousedown", e => {{
  const r = gCanvas.getBoundingClientRect();
  const w = gWorld(e.clientX - r.left, e.clientY - r.top);
  gLast = {{ x: e.clientX, y: e.clientY }};
  const h = gHit(w.x, w.y);
  if (h) {{ gDrag = h; gSel = h; renderInspector(h); return; }}
  gPan = true;
}});
window.addEventListener("mousemove", e => {{
  if (activeTab !== "graph") return;
  const r = gCanvas.getBoundingClientRect();
  if (gDrag) {{
    const w = gWorld(e.clientX - r.left, e.clientY - r.top);
    gDrag.x = w.x; gDrag.y = w.y; gDrag.vx = 0; gDrag.vy = 0;
  }} else if (gPan) {{
    gCam.x += e.clientX - gLast.x; gCam.y += e.clientY - gLast.y;
    gLast = {{ x: e.clientX, y: e.clientY }};
  }} else if (r.width > 0) {{
    const w = gWorld(e.clientX - r.left, e.clientY - r.top);
    gHov = gHit(w.x, w.y);
  }}
}});
window.addEventListener("mouseup", () => {{ gDrag = null; gPan = false; }});
gCanvas.addEventListener("wheel", e => {{
  e.preventDefault();
  gCam.zoom = Math.max(0.3, Math.min(3.0, gCam.zoom * (e.deltaY < 0 ? 1.1 : 0.9)));
}}, {{ passive: false }});

function tickGraph(now) {{
  if (activeTab === "graph") {{
    if (gSteps > 0 || gDrag) {{
      if (gSteps > 0) gSteps--;
      for (let i = 0; i < gNodes.length; i++) {{
        const a = gNodes[i]; a.vx += -a.x * 0.006; a.vy += -a.y * 0.006;
        for (let j = i + 1; j < gNodes.length; j++) {{
          const b = gNodes[j]; const dx = a.x - b.x, dy = a.y - b.y;
          const d2 = dx * dx + dy * dy + 500, d = Math.sqrt(d2), f = 14000 / d2;
          a.vx += (dx / d) * f; a.vy += (dy / d) * f; b.vx -= (dx / d) * f; b.vy -= (dy / d) * f;
        }}
      }}
      for (const e of gEdges) {{
        const dx = e.target.x - e.source.x, dy = e.target.y - e.source.y;
        const d = Math.sqrt(dx * dx + dy * dy) || 1, f = (d - 195) * 0.015;
        e.source.vx += (dx / d) * f; e.source.vy += (dy / d) * f;
        e.target.vx -= (dx / d) * f; e.target.vy -= (dy / d) * f;
      }}
      for (const n of gNodes) {{ if (n !== gDrag) {{ n.vx *= 0.8; n.vy *= 0.8; n.x += n.vx; n.y += n.vy; }} }}
    }}
    const r = gCanvas.getBoundingClientRect();
    if (r.width > 0 && r.height > 0) {{
      const cs = getComputedStyle(document.documentElement);
      const cBar = cs.getPropertyValue("--bar").trim();
      const cBdr = cs.getPropertyValue("--border").trim();
      const cTxt = cs.getPropertyValue("--text").trim();
      const cMut = cs.getPropertyValue("--muted").trim();
      const cAcc = cs.getPropertyValue("--accent").trim();
      const focus = gHov || gSel;
      const t = (now * 0.00035) % 1;

      gCtx.clearRect(0, 0, r.width, r.height);
      gCtx.save();
      gCtx.translate(r.width / 2 + gCam.x, r.height / 2 + gCam.y);
      gCtx.scale(gCam.zoom, gCam.zoom);

      for (const e of gEdges) {{
        const hi = focus && (e.source === focus || e.target === focus);
        gCtx.beginPath();
        gCtx.moveTo(e.source.x, e.source.y);
        gCtx.lineTo(e.target.x, e.target.y);
        gCtx.strokeStyle = hi ? cAcc : cBdr;
        gCtx.lineWidth = hi ? 1.8 : 1;
        gCtx.stroke();
        const p = (t + e.phase) % 1;
        gCtx.beginPath();
        gCtx.arc(e.source.x + (e.target.x - e.source.x) * p, e.source.y + (e.target.y - e.source.y) * p, hi ? 3 : 2, 0, Math.PI * 2);
        gCtx.fillStyle = hi ? cAcc : cMut;
        gCtx.fill();
      }}
      for (const n of gNodes) {{
        const hi = n === gSel || n === gHov;
        const x = n.x - n.w / 2, y = n.y - n.h / 2;
        gCtx.fillStyle = cBar;
        gCtx.strokeStyle = hi ? cAcc : cBdr;
        gCtx.lineWidth = hi ? 2 : 1;
        gCtx.fillRect(x, y, n.w, n.h);
        gCtx.strokeRect(x, y, n.w, n.h);
        gCtx.fillStyle = langColor(n.language);
        gCtx.fillRect(x, y, 3, n.h);
        gCtx.fillStyle = cTxt;
        gCtx.font = "600 11px ui-monospace, Consolas, monospace";
        gCtx.fillText(n.label.slice(0, 20), x + 9, y + 16);
        gCtx.fillStyle = cMut;
        gCtx.font = "10px ui-monospace, Consolas, monospace";
        gCtx.fillText(`~${{fmt(n.tokens)}} tok`, x + 9, y + 30);
      }}
      gCtx.restore();
    }}
  }}
  requestAnimationFrame(tickGraph);
}}

window.addEventListener("resize", () => {{
  if (activeTab === "treemap") drawTreemap();
  if (activeTab === "graph") resizeGraph();
}});

rebuildGraphData();
applyI18n();
requestAnimationFrame(tickGraph);
</script>
</body>
</html>
"""
