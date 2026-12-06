<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>CaptionForge Studio — Auto-Caption & Subtitle Generator</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Bangers&family=Inter:wght@500;600;700;800&family=Montserrat:wght@700;800;900&family=Oswald:wght@600;700&family=Poppins:wght@600;700;800&display=swap" rel="stylesheet" />
  <style>
    :root {
      --bg-app: #090a0f;
      --bg-panel: #12141d;
      --bg-card: #181b26;
      --bg-input: #222636;
      --border: #2d3348;
      --text-main: #f8fafc;
      --text-muted: #94a3b8;
      --accent: #7c3aed;
      --accent-2: #06b6d4;
      --success: #10b981;
      --danger: #ef4444;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      -webkit-tap-highlight-color: transparent;
    }

    body {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background: var(--bg-app);
      color: var(--text-main);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }

    header {
      background: var(--bg-panel);
      border-bottom: 1px solid var(--border);
      padding: 10px 14px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      position: sticky;
      top: 0;
      z-index: 40;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 8px;
      font-weight: 800;
      font-size: 1rem;
    }

    .brand-tag {
      background: linear-gradient(135deg, var(--accent), var(--accent-2));
      color: #fff;
      padding: 3px 7px;
      border-radius: 6px;
      font-size: 0.75rem;
    }

    button, .btn-label {
      font-family: inherit;
      font-size: 0.84rem;
      font-weight: 700;
      border: 1px solid var(--border);
      background: var(--bg-card);
      color: var(--text-main);
      padding: 9px 12px;
      border-radius: 8px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      user-select: none;
    }

    button:active, .btn-label:active {
      opacity: 0.85;
      transform: scale(0.98);
    }

    button:disabled {
      opacity: 0.45;
      pointer-events: none;
    }

    .btn-primary {
      background: var(--accent);
      border-color: var(--accent);
      color: #fff;
    }

    .btn-cyan {
      background: #0891b2;
      border-color: var(--accent-2);
      color: #fff;
    }

    .btn-green {
      background: #059669;
      border-color: var(--success);
      color: #fff;
    }

    .btn-danger {
      color: #fca5a5;
      border-color: rgba(239, 68, 68, 0.4);
    }

    .btn-sm {
      padding: 6px 9px;
      font-size: 0.75rem;
    }

    /* Stage */
    .workspace {
      display: flex;
      flex-direction: column;
      flex: 1;
      width: 100%;
      max-width: 1280px;
      margin: 0 auto;
    }

    @media (min-width: 900px) {
      .workspace {
        flex-direction: row;
        height: calc(100vh - 52px);
        overflow: hidden;
      }
    }

    .stage-box {
      background: #050608;
      padding: 10px 12px;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 8px;
      border-bottom: 1px solid var(--border);
    }

    @media (min-width: 900px) {
      .stage-box {
        width: 45%;
        border-bottom: none;
        border-right: 1px solid var(--border);
        justify-content: center;
      }
    }

    .ratio-row {
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 6px;
      width: 100%;
    }

    .seg-group {
      display: inline-flex;
      background: var(--bg-panel);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 2px;
    }

    .seg-btn {
      border: none;
      background: transparent;
      color: var(--text-muted);
      padding: 5px 9px;
      font-size: 0.74rem;
      border-radius: 6px;
    }

    .seg-btn.active {
      background: var(--accent);
      color: #fff;
    }

    .canvas-frame {
      position: relative;
      width: 100%;
      height: 44vh;
      min-height: 250px;
      max-height: 520px;
      background: #0d1017;
      border: 1px solid var(--border);
      border-radius: 12px;
      display: flex;
      align-items: center;
      justify-content: center;
      overflow: hidden;
    }

    @media (min-width: 900px) {
      .canvas-frame {
        height: 66vh;
        max-height: 680px;
      }
    }

    #previewCanvas {
      max-width: 100%;
      max-height: 100%;
      display: block;
    }

    .start-overlay {
      position: absolute;
      inset: 0;
      background: rgba(9, 10, 15, 0.94);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      padding: 18px;
      gap: 10px;
      z-index: 10;
    }

    .start-overlay.hidden {
      display: none;
    }

    .player-bar {
      width: 100%;
      background: var(--bg-panel);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 8px 10px;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    input[type="range"] {
      -webkit-appearance: none;
      width: 100%;
      height: 6px;
      background: var(--bg-input);
      border-radius: 99px;
      outline: none;
    }

    input[type="range"]::-webkit-slider-thumb {
      -webkit-appearance: none;
      width: 16px;
      height: 16px;
      border-radius: 50%;
      background: var(--accent-2);
      border: 2px solid #fff;
    }

    .time-readout {
      font-size: 0.75rem;
      color: var(--text-muted);
      font-variant-numeric: tabular-nums;
      min-width: 78px;
      text-align: right;
    }

    /* Tabs & Controls */
    .controls-box {
      flex: 1;
      display: flex;
      flex-direction: column;
      background: var(--bg-panel);
      overflow: hidden;
    }

    .tab-bar {
      display: flex;
      overflow-x: auto;
      background: var(--bg-app);
      border-bottom: 1px solid var(--border);
    }

    .tab-btn {
      flex: 1;
      min-width: 76px;
      border: none;
      border-bottom: 2px solid transparent;
      border-radius: 0;
      background: transparent;
      color: var(--text-muted);
      padding: 11px 8px;
      font-size: 0.78rem;
      white-space: nowrap;
    }

    .tab-btn.active {
      color: #fff;
      border-bottom-color: var(--accent-2);
      background: var(--bg-panel);
    }

    .tab-pane {
      display: none;
      padding: 14px;
      flex-direction: column;
      gap: 12px;
      overflow-y: auto;
      flex: 1;
    }

    .tab-pane.active {
      display: flex;
    }

    .card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .card-head {
      font-size: 0.85rem;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
    }

    /* Native Label Dropzone for Android WebView compatibility */
    .upload-label-box {
      border: 2px dashed #3d4563;
      border-radius: 10px;
      padding: 18px 12px;
      text-align: center;
      background: rgba(34, 38, 54, 0.55);
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 6px;
      cursor: pointer;
    }

    .grid-2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 10px;
    }

    @media (max-width: 420px) {
      .grid-2 {
        grid-template-columns: 1fr;
      }
    }

    .field {
      display: flex;
      flex-direction: column;
      gap: 4px;
    }

    .field label {
      font-size: 0.74rem;
      font-weight: 600;
      color: var(--text-muted);
      display: flex;
      justify-content: space-between;
    }

    select, input[type="text"], input[type="password"], input[type="number"], textarea {
      width: 100%;
      background: var(--bg-input);
      border: 1px solid var(--border);
      color: var(--text-main);
      border-radius: 8px;
      padding: 8px 10px;
      font-family: inherit;
      font-size: 0.84rem;
    }

    textarea {
      min-height: 74px;
      resize: vertical;
    }

    input[type="color"] {
      width: 100%;
      height: 36px;
      border: 1px solid var(--border);
      border-radius: 8px;
      background: var(--bg-input);
      padding: 2px;
    }

    /* Templates Grid */
    .tpl-grid {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 8px;
    }

    @media (min-width: 520px) {
      .tpl-grid {
        grid-template-columns: repeat(4, 1fr);
      }
    }

    .tpl-card {
      background: var(--bg-input);
      border: 2px solid var(--border);
      border-radius: 8px;
      padding: 10px 6px;
      text-align: center;
      cursor: pointer;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 5px;
      min-height: 70px;
    }

    .tpl-card.active {
      border-color: var(--accent-2);
      background: rgba(6, 182, 212, 0.15);
    }

    /* Segments */
    .seg-list {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .seg-item {
      background: var(--bg-input);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 9px;
      display: flex;
      flex-direction: column;
      gap: 7px;
    }

    .seg-item.current {
      border-color: var(--accent-2);
    }

    .seg-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 6px;
    }

    .time-box {
      width: 64px !important;
      padding: 4px 6px !important;
      font-size: 0.75rem !important;
      text-align: center;
    }

    /* Progress & Toast */
    .prog-box {
      display: none;
      flex-direction: column;
      gap: 5px;
      background: var(--bg-input);
      padding: 9px 11px;
      border-radius: 8px;
      border: 1px solid var(--border);
    }

    .prog-box.show {
      display: flex;
    }

    .prog-bar {
      width: 100%;
      height: 8px;
      background: #0b0d13;
      border-radius: 99px;
      overflow: hidden;
    }

    .prog-fill {
      height: 100%;
      width: 0%;
      background: linear-gradient(90deg, var(--accent), var(--accent-2));
    }

    .badge {
      font-size: 0.72rem;
      padding: 2px 8px;
      border-radius: 99px;
      background: rgba(16, 185, 129, 0.16);
      color: #6ee7b7;
      border: 1px solid rgba(16, 185, 129, 0.35);
    }

    .hint {
      font-size: 0.74rem;
      color: var(--text-muted);
      line-height: 1.4;
    }

    .modal-bg {
      position: fixed;
      inset: 0;
      background: rgba(0,0,0,0.78);
      display: none;
      align-items: center;
      justify-content: center;
      padding: 16px;
      z-index: 90;
    }

    .modal-bg.open {
      display: flex;
    }

    .modal-box {
      background: var(--bg-panel);
      border: 1px solid var(--border);
      border-radius: 12px;
      max-width: 440px;
      width: 100%;
      padding: 16px;
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .toast {
      position: fixed;
      bottom: 16px;
      left: 50%;
      transform: translateX(-50%);
      background: #1e2333;
      border: 1px solid var(--accent-2);
      color: #fff;
      padding: 8px 15px;
      border-radius: 99px;
      font-size: 0.8rem;
      font-weight: 700;
      z-index: 120;
      display: none;
    }

    .toast.show {
      display: block;
    }
  </style>
</head>
<body>

  <header>
    <div class="brand">
      <span class="brand-tag">CF</span>
      <span>CaptionForge Studio</span>
    </div>
    <div style="display:flex; gap:6px;">
      <button class="btn-sm" id="btnOpenApi">🔑 API Key</button>
      <button class="btn-primary btn-sm" id="btnHeaderExport">⬇ Export</button>
    </div>
  </header>

  <main class="workspace">
    <!-- VIDEO & CANVAS STAGE -->
    <section class="stage-box">
      <div class="ratio-row">
        <div class="seg-group" id="ratioGroup">
          <button class="seg-btn active" data-ratio="9:16">9:16</button>
          <button class="seg-btn" data-ratio="4:5">4:5</button>
          <button class="seg-btn" data-ratio="1:1">1:1</button>
          <button class="seg-btn" data-ratio="16:9">16:9</button>
        </div>
        <div class="seg-group" id="fitGroup">
          <button class="seg-btn active" data-fit="fit">Fit (Blur BG)</button>
          <button class="seg-btn" data-fit="fill">Fill / Crop</button>
        </div>
      </div>

      <div class="canvas-frame">
        <canvas id="previewCanvas" width="720" height="1280"></canvas>
        <div class="start-overlay" id="startOverlay">
          <div style="font-size:2rem;">🎬</div>
          <div style="font-weight:800; font-size:0.98rem;">Ready to Create Viral Captions</div>
          <div class="hint" style="max-width:270px;">Tap below to test with the built-in Hinglish Demo Reel or upload a video from your phone.</div>
          <div style="display:flex; gap:8px; flex-wrap:wrap; justify-content:center;">
            <button class="btn-primary" id="btnHeroDemo">✨ Load Demo Video</button>
            <label for="videoFileInput" class="btn-label">📁 Upload Video</label>
          </div>
        </div>
      </div>

      <div class="player-bar">
        <button class="btn-primary btn-sm" id="btnPlayPause" style="min-width:38px;">▶</button>
        <input type="range" id="seekBar" min="0" max="12" step="0.05" value="0" />
        <div class="time-readout" id="timeDisplay">00:00 / 00:12</div>
      </div>
    </section>

    <!-- CONTROLS PANEL -->
    <section class="controls-box">
      <nav class="tab-bar">
        <button class="tab-btn active" data-tab="pane-source">1. Video & AI</button>
        <button class="tab-btn" data-tab="pane-templates">2. Templates</button>
        <button class="tab-btn" data-tab="pane-style">3. Style</button>
        <button class="tab-btn" data-tab="pane-captions">4. Captions</button>
        <button class="tab-btn" data-tab="pane-export">5. Export</button>
      </nav>

      <!-- TAB 1: SOURCE & AUTO-CAPTION -->
      <div class="tab-pane active" id="pane-source">
        <div class="card">
          <div class="card-head">
            <span>Video Source</span>
            <span class="badge" id="statusBadge">No Video</span>
          </div>

          <input type="file" id="videoFileInput" accept="video/*,.mp4,.webm,.mov" style="position:absolute; left:-9999px; width:1px; height:1px; opacity:0;" />
          <label for="videoFileInput" class="upload-label-box" id="dropLabel">
            <div style="font-size:1.5rem;">📤</div>
            <div style="font-weight:800; font-size:0.86rem;">Tap Here to Select Video (.MP4 / .WEBM / .MOV)</div>
            <div class="hint">100% client-side mobile WebView compatible</div>
          </label>

          <button class="btn-cyan" id="btnLoadDemo">✨ Load Demo Video (Hinglish Sample)</button>
        </div>

        <div class="card">
          <div class="card-head">
            <span>1-Click Auto-Caption Generator</span>
            <span class="hint">3-Tier Engine</span>
          </div>

          <div class="grid-2">
            <div class="field">
              <label for="langSelect">Language</label>
              <select id="langSelect">
                <option value="Hinglish" selected>Hinglish</option>
                <option value="Hindi">Hindi (हिन्दी)</option>
                <option value="English">English</option>
                <option value="Auto-Detect">Auto-Detect</option>
              </select>
            </div>
            <div class="field">
              <label for="tierSelect">Caption Engine</label>
              <select id="tierSelect">
                <option value="auto">Auto (Best Available)</option>
                <option value="api">Tier 1: Cloud AI API</option>
                <option value="speech">Tier 2: Browser Speech</option>
                <option value="offline">Tier 3: Audio VAD + Script</option>
              </select>
            </div>
          </div>

          <div class="field">
            <label for="scriptInput">
              <span>Paste Script / SRT (Auto-syncs with voice peaks)</span>
              <span style="color:var(--accent-2); cursor:pointer;" id="btnInsertSample">Sample Text</span>
            </label>
            <textarea id="scriptInput" placeholder="Paste your Hinglish, Hindi, or English script here..."></textarea>
          </div>

          <button class="btn-primary" id="btnGenerateCaptions" style="padding:11px; font-size:0.9rem;">
            ⚡ Generate Captions (1-Click)
          </button>

          <div class="prog-box" id="capProgBox">
            <div style="display:flex; justify-content:space-between; font-size:0.75rem;">
              <span id="capProgMsg">Processing...</span>
              <span id="capProgPct">0%</span>
            </div>
            <div class="prog-bar"><div class="prog-fill" id="capProgFill"></div></div>
          </div>
        </div>
      </div>

      <!-- TAB 2: ANIMATED TEMPLATES -->
      <div class="tab-pane" id="pane-templates">
        <div class="card">
          <div class="card-head"><span>8 Animated Presets (No Watermark)</span></div>
          <div class="tpl-grid" id="tplGrid"></div>
        </div>
      </div>

      <!-- TAB 3: STYLE & POSITION -->
      <div class="tab-pane" id="pane-style">
        <div class="card">
          <div class="card-head"><span>Font & Position</span></div>
          <div class="grid-2">
            <div class="field">
              <label for="fontSelect">Font Family</label>
              <select id="fontSelect">
                <option value="Montserrat">Montserrat</option>
                <option value="Poppins">Poppins</option>
                <option value="Bangers">Bangers</option>
                <option value="Oswald">Oswald</option>
                <option value="Inter">Inter</option>
              </select>
            </div>
            <div class="field">
              <label for="wordsPerLineSelect">Words Per Line</label>
              <select id="wordsPerLineSelect">
                <option value="1">1 Word</option>
                <option value="3" selected>2–3 Words</option>
                <option value="5">4–6 Words</option>
              </select>
            </div>
          </div>

          <div class="grid-2">
            <div class="field">
              <label for="fontSizeRange">Font Size <span id="lblFontSize">56px</span></label>
              <input type="range" id="fontSizeRange" min="28" max="92" value="56" />
            </div>
            <div class="field">
              <label for="posYRange">Vertical Position <span id="lblPosY">74%</span></label>
              <input type="range" id="posYRange" min="15" max="90" value="74" />
            </div>
          </div>

          <div class="grid-2">
            <div class="field">
              <label for="strokeRange">Outline Thickness <span id="lblStroke">8px</span></label>
              <input type="range" id="strokeRange" min="0" max="16" value="8" />
            </div>
            <div class="field">
              <label for="casingSelect">Text Casing</label>
              <select id="casingSelect">
                <option value="upper">UPPERCASE</option>
                <option value="normal">Normal Case</option>
              </select>
            </div>
          </div>
        </div>

        <div class="card">
          <div class="card-head"><span>Colors & Background 
