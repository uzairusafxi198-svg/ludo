import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="ABUZAR - 4-Player Ludo",
    page_icon="🎲",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1rem;
            padding-bottom: 1rem;
            max-width: 1240px;
        }
        .abuzar-hero {
            text-align: center;
            margin-bottom: 0.7rem;
            padding: 0.65rem 1.2rem;
            border-radius: 18px;
            background: radial-gradient(circle at top, #1e293b 0%, #090d16 100%);
            border: 1px solid rgba(255, 255, 255, 0.14);
            box-shadow: 0 14px 32px rgba(0, 0, 0, 0.45);
        }
        .abuzar-title {
            font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
            font-size: clamp(3rem, 7.2vw, 5.4rem);
            font-weight: 900;
            letter-spacing: 0.24em;
            margin: 0;
            line-height: 1.05;
            background: linear-gradient(90deg, #ff5252, #ffb300, #2ecc71, #3b82f6, #ff5252);
            background-size: 200% auto;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-transform: uppercase;
            filter: drop-shadow(0 4px 12px rgba(59, 130, 246, 0.25));
        }
        .abuzar-subtitle {
            color: #94a3b8;
            font-size: 0.92rem;
            letter-spacing: 0.16em;
            text-transform: uppercase;
            margin-top: 0.3rem;
            font-weight: 700;
        }
    </style>
    <div class="abuzar-hero">
        <h1 class="abuzar-title">ABUZAR</h1>
        <div class="abuzar-subtitle">4-Player Ludo Arena &bull; 2 Physical Players vs 2 CPU</div>
    </div>
    """,
    unsafe_allow_html=True,
)

LUDO_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>ABUZAR Ludo</title>
<style>
  :root {
    --red: #ef4444;
    --red-dark: #991b1b;
    --red-glow: rgba(239, 68, 68, 0.45);
    --red-light: #fee2e2;

    --green: #22c55e;
    --green-dark: #166534;
    --green-glow: rgba(34, 197, 94, 0.45);
    --green-light: #dcfce7;

    --yellow: #eab308;
    --yellow-dark: #854d0e;
    --yellow-glow: rgba(234, 179, 8, 0.45);
    --yellow-light: #fef9c3;

    --blue: #3b82f6;
    --blue-dark: #1e40af;
    --blue-glow: rgba(59, 130, 246, 0.45);
    --blue-light: #dbeafe;

    --bg: #070b14;
    --panel: rgba(20, 29, 47, 0.92);
    --panel-alt: rgba(11, 17, 30, 0.75);
    --border: rgba(255, 255, 255, 0.12);
    --text: #f8fafc;
    --muted: #94a3b8;
  }

  * { box-sizing: border-box; margin: 0; padding: 0; user-select: none; }

  body {
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    background: radial-gradient(circle at 50% 0%, #131c31 0%, var(--bg) 75%);
    color: var(--text);
    display: flex;
    justify-content: center;
    align-items: flex-start;
    min-height: 100vh;
    padding: 8px;
  }

  .app-shell {
    display: grid;
    grid-template-columns: minmax(320px, 600px) 340px;
    gap: 18px;
    width: 100%;
    max-width: 960px;
    align-items: start;
  }

  @media (max-width: 900px) {
    .app-shell {
      grid-template-columns: 1fr;
      max-width: 580px;
    }
  }

  /* Board Frame */
  .board-card {
    background: linear-gradient(145deg, #1e293b, #0f172a);
    border: 1px solid rgba(255, 255, 255, 0.16);
    border-radius: 22px;
    padding: 14px;
    box-shadow: 0 24px 55px rgba(0, 0, 0, 0.6), inset 0 1px 0 rgba(255,255,255,0.12);
    position: relative;
  }

  .board {
    display: grid;
    grid-template-columns: repeat(15, 1fr);
    grid-template-rows: repeat(15, 1fr);
    aspect-ratio: 1 / 1;
    width: 100%;
    background: #f8fafc;
    border: 4px solid #334155;
    border-radius: 12px;
    overflow: hidden;
    position: relative;
    box-shadow: inset 0 0 18px rgba(15, 23, 42, 0.14);
  }

  .cell {
    border: 0.6px solid #cbd5e1;
    position: relative;
    display: flex;
    justify-content: center;
    align-items: center;
    background: #ffffff;
  }

  /* Colored Yards */
  .yard {
    grid-column: span 6;
    grid-row: span 6;
    padding: 13%;
    display: flex;
    justify-content: center;
    align-items: center;
    border: 1px solid rgba(0,0,0,0.18);
    position: relative;
  }
  .yard-red { background: linear-gradient(135deg, #f87171, var(--red) 55%, var(--red-dark)); }
  .yard-green { background: linear-gradient(135deg, #4ade80, var(--green) 55%, var(--green-dark)); }
  .yard-yellow { background: linear-gradient(135deg, #fde047, var(--yellow) 55%, var(--yellow-dark)); }
  .yard-blue { background: linear-gradient(135deg, #60a5fa, var(--blue) 55%, var(--blue-dark)); }

  .yard-inner {
    background: #ffffff;
    width: 100%;
    height: 100%;
    border-radius: 18px;
    display: grid;
    grid-template-columns: 1fr 1fr;
    grid-template-rows: 1fr 1fr;
    gap: 15%;
    padding: 15%;
    box-shadow: 0 8px 18px rgba(0,0,0,0.22), inset 0 2px 6px rgba(0,0,0,0.08);
  }

  .yard-slot {
    border-radius: 50%;
    position: relative;
    display: flex;
    justify-content: center;
    align-items: center;
    box-shadow: inset 0 2px 5px rgba(0,0,0,0.15);
  }
  .yard-red .yard-slot { background: var(--red-light); border: 2.5px solid var(--red); }
  .yard-green .yard-slot { background: var(--green-light); border: 2.5px solid var(--green); }
  .yard-yellow .yard-slot { background: var(--yellow-light); border: 2.5px solid var(--yellow); }
  .yard-blue .yard-slot { background: var(--blue-light); border: 2.5px solid var(--blue); }

  /* Center Home */
  .center-home {
    grid-column: 7 / span 3;
    grid-row: 7 / span 3;
    position: relative;
    background: conic-gradient(
      from -45deg,
      var(--green) 0deg 90deg,
      var(--yellow) 90deg 180deg,
      var(--blue) 180deg 270deg,
      var(--red) 270deg 360deg
    );
    border: 1.5px solid #334155;
    box-shadow: inset 0 0 14px rgba(0,0,0,0.35);
  }

  .center-badge {
    position: absolute;
    inset: 25%;
    background: radial-gradient(circle at 35% 35%, #1e293b, #020617);
    color: #fbbf24;
    border-radius: 50%;
    display: flex;
    justify-content: center;
    align-items: center;
    font-weight: 900;
    font-size: 9px;
    letter-spacing: 0.1em;
    border: 2px solid #ffffff;
    box-shadow: 0 4px 10px rgba(0,0,0,0.5);
    z-index: 4;
  }

  .home-finished-dots {
    position: absolute;
    inset: 0;
    pointer-events: none;
    z-index: 3;
  }

  /* Track Colors & Arrows */
  .bg-red { background: linear-gradient(145deg, #f87171, var(--red)); }
  .bg-green { background: linear-gradient(145deg, #4ade80, var(--green)); }
  .bg-yellow { background: linear-gradient(145deg, #facc15, var(--yellow)); }
  .bg-blue { background: linear-gradient(145deg, #60a5fa, var(--blue)); }

  .safe-star::after {
    content: "★";
    color: rgba(15, 23, 42, 0.34);
    font-size: 16px;
    font-weight: bold;
    pointer-events: none;
  }
  .bg-red.safe-star::after,
  .bg-green.safe-star::after,
  .bg-blue.safe-star::after {
    color: rgba(255, 255, 255, 0.92);
    text-shadow: 0 1px 2px rgba(0,0,0,0.35);
  }

  /* 3D Glossy Tokens */
  .token {
    width: 76%;
    height: 76%;
    max-width: 28px;
    max-height: 28px;
    border-radius: 50%;
    border: 2.5px solid #ffffff;
    box-shadow:
      0 4px 8px rgba(0,0,0,0.45),
      inset 0 2px 3px rgba(255,255,255,0.65),
      inset 0 -3px 5px rgba(0,0,0,0.35);
    position: absolute;
    transition: transform 0.16s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.16s ease;
    z-index: 10;
    display: flex;
    justify-content: center;
    align-items: center;
  }

  .token::after {
    content: "";
    width: 44%;
    height: 44%;
    border-radius: 50%;
    background: rgba(255,255,255,0.5);
    box-shadow: 0 1px 2px rgba(0,0,0,0.2);
  }

  .token-red { background: radial-gradient(circle at 32% 28%, #fca5a5, var(--red) 45%, var(--red-dark)); }
  .token-green { background: radial-gradient(circle at 32% 28%, #86efac, var(--green) 45%, var(--green-dark)); }
  .token-yellow { background: radial-gradient(circle at 32% 28%, #fef08a, var(--yellow) 45%, var(--yellow-dark)); }
  .token-blue { background: radial-gradient(circle at 32% 28%, #93c5fd, var(--blue) 45%, var(--blue-dark)); }

  .token.movable {
    cursor: pointer;
    animation: pulseToken 0.75s infinite alternate;
    z-index: 28;
  }
  .token.movable:hover {
    filter: brightness(1.12);
  }

  @keyframes pulseToken {
    from {
      transform: scale(1.06) translateY(-1px);
      box-shadow: 0 0 0 3px #ffffff, 0 0 12px #fbbf24, 0 5px 10px rgba(0,0,0,0.5);
    }
    to {
      transform: scale(1.25) translateY(-3px);
      box-shadow: 0 0 0 4px #fef08a, 0 0 20px #f59e0b, 0 8px 14px rgba(0,0,0,0.6);
    }
  }

  .cluster-1 { transform: translate(-24%, -24%) scale(0.8); }
  .cluster-2 { transform: translate(24%, -24%) scale(0.8); }
  .cluster-3 { transform: translate(-24%, 24%) scale(0.8); }
  .cluster-4 { transform: translate(24%, 24%) scale(0.8); }

  /* Side Panel */
  .side-panel {
    display: flex;
    flex-direction: column;
    gap: 12px;
  }

  .card {
    background: var(--panel);
    backdrop-filter: blur(10px);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 14px;
    box-shadow: 0 12px 28px rgba(0,0,0,0.35);
  }

  .card-title {
    font-size: 11.5px;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--muted);
    font-weight: 800;
    margin-bottom: 10px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }

  .player-list {
    display: flex;
    flex-direction: column;
    gap: 7px;
  }

  .player-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 8px 11px;
    border-radius: 12px;
    background: var(--panel-alt);
    border: 1.5px solid rgba(255,255,255,0.06);
    transition: all 0.2s ease;
  }

  .player-row.active {
    background: rgba(30, 41, 59, 0.98);
    border-color: #fbbf24;
    box-shadow: 0 0 16px rgba(251, 191, 36, 0.18);
    transform: translateX(3px);
  }

  .p-info {
    display: flex;
    align-items: center;
    gap: 8px;
  }

  .p-dot {
    width: 14px;
    height: 14px;
    border-radius: 50%;
    border: 2px solid #fff;
    box-shadow: 0 0 8px rgba(255,255,255,0.3);
  }

  .p-name {
    font-weight: 700;
    font-size: 13.5px;
  }

  .p-badge {
    font-size: 10px;
    padding: 2px 6px;
    border-radius: 6px;
    font-weight: 800;
    text-transform: uppercase;
    background: rgba(255,255,255,0.1);
    color: #cbd5e1;
  }

  .p-badge.human { background: rgba(56, 189, 248, 0.2); color: #7dd3fc; }
  .p-badge.cpu { background: rgba(168, 85, 247, 0.2); color: #d8b4fe; }

  .p-score {
    font-size: 12px;
    font-weight: 800;
    color: #e2e8f0;
  }

  /* 3D Pip Dice */
  .dice-area {
    display: flex;
    align-items: center;
    gap: 14px;
  }

  .dice-3d-btn {
    width: 74px;
    height: 74px;
    background: linear-gradient(145deg, #ffffff, #e2e8f0);
    border-radius: 16px;
    border: 2px solid #cbd5e1;
    box-shadow:
      0 8px 0 #94a3b8,
      0 14px 22px rgba(0,0,0,0.45),
      inset 0 2px 4px #ffffff;
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    grid-template-rows: repeat(3, 1fr);
    padding: 10px;
    cursor: pointer;
    transition: transform 0.12s ease, box-shadow 0.12s ease;
    flex-shrink: 0;
  }

  .dice-3d-btn:hover:not(:disabled) {
    transform: translateY(-2px);
    box-shadow:
      0 10px 0 #94a3b8,
      0 16px 26px rgba(0,0,0,0.5),
      inset 0 2px 4px #ffffff;
  }

  .dice-3d-btn:active:not(:disabled) {
    transform: translateY(5px);
    box-shadow:
      0 3px 0 #94a3b8,
      0 6px 12px rgba(0,0,0,0.4);
  }

  .dice-3d-btn:disabled {
    cursor: not-allowed;
    opacity: 0.78;
  }

  .dice-3d-btn.rolling {
    animation: tumbleDice 0.32s infinite;
  }

  @keyframes tumbleDice {
    0% { transform: rotate(0deg) scale(1.06); }
    25% { transform: rotate(-16deg) scale(1.12); }
    50% { transform: rotate(15deg) scale(1.06); }
    75% { transform: rotate(-12deg) scale(1.12); }
    100% { transform: rotate(0deg) scale(1.06); }
  }

  .pip {
    width: 11px;
    height: 11px;
    border-radius: 50%;
    background: radial-gradient(circle at 30% 30%, #334155, #0f172a);
    align-self: center;
    justify-self: center;
    opacity: 0;
    box-shadow: inset 0 1px 2px rgba(255,255,255,0.35);
    transition: opacity 0.08s ease;
  }
  .pip.active { opacity: 1; }
  .pip.red-pip { background: radial-gradient(circle at 30% 30%, #f87171, #b91c1c); }

  .turn-controls {
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 7px;
  }

  .turn-status {
    font-size: 13px;
    font-weight: 700;
    color: #f1f5f9;
    line-height: 1.35;
    min-height: 34px;
  }

  .btn-row {
    display: flex;
    gap: 6px;
  }

  .btn {
    padding: 9px 12px;
    border: none;
    border-radius: 10px;
    font-weight: 800;
    font-size: 12.5px;
    cursor: pointer;
    transition: all 0.15s ease;
    text-transform: uppercase;
    letter-spacing: 0.05em;
  }

  .btn-primary {
    flex: 1;
    background: linear-gradient(135deg, #3b82f6, #1d4ed8);
    color: #fff;
    box-shadow: 0 4px 14px rgba(37, 99, 235, 0.45);
  }
  .btn-primary:hover:not(:disabled) { transform: translateY(-1px); filter: brightness(1.08); }
  .btn-primary:disabled { opacity: 0.4; cursor: not-allowed; box-shadow: none; }

  .btn-secondary {
    background: rgba(255,255,255,0.09);
    color: #e2e8f0;
    font-size: 11px;
    padding: 6px 9px;
  }
  .btn-secondary:hover:not(:disabled) { background: rgba(255,255,255,0.18); }
  .btn-secondary:disabled { opacity: 0.35; cursor: not-allowed; }

  /* Feed */
  .log-feed {
    height: 115px;
    overflow-y: auto;
    font-size: 12px;
    display: flex;
    flex-direction: column;
    gap: 5px;
    padding-right: 4px;
  }
  .log-item {
    padding: 5px 8px;
    border-radius: 7px;
    background: rgba(9, 13, 22, 0.7);
    color: #cbd5e1;
    border-left: 3px solid #64748b;
  }

  /* Winner Banner Overlay */
  .winner-banner {
    position: absolute;
    inset: 14px;
    border-radius: 14px;
    background: rgba(7, 11, 20, 0.88);
    backdrop-filter: blur(6px);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    padding: 24px;
    z-index: 50;
    gap: 12px;
  }
  .winner-banner h2 {
    font-size: 28px;
    font-weight: 900;
    background: linear-gradient(90deg, #fde047, #f59e0b);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }

  /* Setup Modal */
  .modal-backdrop {
    position: fixed;
    inset: 0;
    background: rgba(2, 6, 23, 0.86);
    backdrop-filter: blur(7px);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 100;
    padding: 16px;
  }

  .modal {
    background: #162033;
    border: 1px solid rgba(255,255,255,0.16);
    border-radius: 22px;
    padding: 22px;
    width: 100%;
    max-width: 440px;
    box-shadow: 0 25px 55px rgba(0,0,0,0.65);
  }

  .modal h2 { font-size: 21px; margin-bottom: 4px; font-weight: 900; }
  .modal p { font-size: 13px; color: var(--muted); margin-bottom: 16px; }

  .form-group { margin-bottom: 12px; }
  .form-group label {
    display: block;
    font-size: 11.5px;
    font-weight: 800;
    color: #cbd5e1;
    margin-bottom: 5px;
    text-transform: uppercase;
    letter-spacing: 0.04em;
  }

  select, input[type="text"] {
    width: 100%;
    padding: 9px 11px;
    border-radius: 10px;
    border: 1px solid rgba(255,255,255,0.18);
    background: #0b111e;
    color: #fff;
    font-size: 13px;
    font-weight: 600;
  }

  .grid-2 {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
  }

  .hidden { display: none !important; }
</style>
</head>
<body>

<div class="app-shell">
  <!-- 15x15 Board -->
  <div class="board-card">
    <div id="board" class="board"></div>
    <div id="winnerBanner" class="winner-banner hidden">
      <div style="font-size: 46px;">🏆</div>
      <h2 id="winnerTitle">Champion!</h2>
      <p id="winnerSub" style="color:#cbd5e1; font-size:14px;"></p>
      <div style="display:flex; gap:10px; margin-top:6px;">
        <button id="playAgainBtn" class="btn btn-primary">Play Again</button>
        <button id="bannerSetupBtn" class="btn btn-secondary">Change Setup</button>
      </div>
    </div>
  </div>

  <!-- Right Panel -->
  <div class="side-panel">
    <div class="card">
      <div class="card-title">
        <span>Dice &amp; Turn</span>
        <div style="display:flex; gap:5px;">
          <button id="speedToggle" class="btn btn-secondary" title="Toggle Animation Speed">⚡ 1x</button>
          <button id="soundToggle" class="btn btn-secondary" title="Toggle Sound">🔊</button>
          <button id="openSetupBtn" class="btn btn-secondary">⚙ Setup</button>
        </div>
      </div>
      <div class="dice-area">
        <button id="diceBtn" class="dice-3d-btn" disabled aria-label="Roll Dice">
          <span class="pip" data-p="0"></span>
          <span class="pip" data-p="1"></span>
          <span class="pip" data-p="2"></span>
          <span class="pip" data-p="3"></span>
          <span class="pip" data-p="4"></span>
          <span class="pip" data-p="5"></span>
          <span class="pip" data-p="6"></span>
          <span class="pip" data-p="7"></span>
          <span class="pip" data-p="8"></span>
        </button>
        <div class="turn-controls">
          <div id="turnStatus" class="turn-status">Open setup to begin</div>
          <div class="btn-row">
            <button id="rollBtn" class="btn btn-primary" disabled>Roll Dice</button>
            <button id="undoBtn" class="btn btn-secondary" disabled title="Undo Last Human Move">↩ Undo</button>
          </div>
        </div>
      </div>
    </div>

    <div class="card">
      <div class="card-title">
        <span>Players (2 Human + 2 CPU)</span>
        <span id="diffBadge" class="p-badge">Medium AI</span>
      </div>
      <div id="playerList" class="player-list"></div>
    </div>

    <div class="card">
      <div class="card-title"><span>Live Match Feed</span></div>
      <div id="logFeed" class="log-feed"></div>
    </div>
  </div>
</div>

<!-- Match Configuration Modal -->
<div id="setupModal" class="modal-backdrop">
  <div class="modal">
    <h2>ABUZAR Ludo Setup</h2>
    <p>2 Physical Players vs 2 Automatic CPU Players</p>

    <div class="form-group">
      <label>Seat Layout (2 Human + 2 CPU)</label>
      <select id="seatPreset">
        <option value="diag">Diagonal: Red &amp; Yellow (Human) vs Green &amp; Blue (CPU)</option>
        <option value="adj">Side-by-Side: Red &amp; Green (Human) vs Yellow &amp; Blue (CPU)</option>
      </select>
    </div>

    <div class="grid-2">
      <div class="form-group">
        <label id="p1Label">Player 1 (Red)</label>
        <input type="text" id="p1Name" value="Abuzar" maxlength="14" />
      </div>
      <div class="form-group">
        <label id="p2Label">Player 2 (Yellow)</label>
        <input type="text" id="p2Name" value="Player 2" maxlength="14" />
      </div>
    </div>

    <div class="form-group">
      <label>CPU AI Difficulty</label>
      <select id="aiDifficulty">
        <option value="easy">Easy — Casual &amp; Random Moves</option>
        <option value="medium" selected>Medium — Tactical Captures &amp; Safe Stars</option>
        <option value="hard">Hard — Threat Avoidance &amp; Rush Strategy</option>
      </select>
    </div>

    <button id="startMatchBtn" class="btn btn-primary" style="width:100%; margin-top:6px;">
      Start Match
    </button>
  </div>
</div>

<script>
(() => {
  // --- Web Audio SFX ---
  let soundEnabled = true;
  let fastMode = false;
  const audioCtx = new (window.AudioContext || window.webkitAudioContext)();

  function playTone(freq, type = 'sine', duration = 0.09, vol = 0.14) {
    if (!soundEnabled) return;
    if (audioCtx.state === 'suspended') audioCtx.resume();
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
    gain.gain.setValueAtTime(vol, audioCtx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + duration);
    osc.connect(gain);
    gain.connect(audioCtx.destination);
    osc.start();
    osc.stop(audioCtx.currentTime + duration);
  }

  const sfx = {
    roll: () => playTone(340, 'triangle', 0.07, 0.12),
    step: () => playTone(540, 'sine', 0.055, 0.1),
    deploy: () => { playTone(440, 'sine', 0.09); setTimeout(() => playTone(660, 'sine', 0.14), 85); },
    capture: () => { playTone(210, 'sawtooth', 0.13, 0.17); setTimeout(() => playTone(140, 'sawtooth', 0.18, 0.17), 100); },
    home: () => { [523, 659, 784].forEach((f, i) => setTimeout(() => playTone(f, 'triangle', 0.14, 0.14), i * 75)); },
    win: () => { [523, 659, 784, 1046].forEach((f, i) => setTimeout(() => playTone(f, 'triangle', 0.24, 0.18), i * 105)); }
  };

  const delay = (ms) => fastMode ? Math.max(40, Math.round(ms * 0.45)) : ms;

  // --- 15x15 Board Geometry ---
  const MAIN_TRACK = [
    [6,1],[6,2],[6,3],[6,4],[6,5],
    [5,6],[4,6],[3,6],[2,6],[1,6],[0,6],
    [0,7],[0,8],
    [1,8],[2,8],[3,8],[4,8],[5,8],
    [6,9],[6,10],[6,11],[6,12],[6,13],[6,14],
    [7,14],[8,14],
    [8,13],[8,12],[8,11],[8,10],[8,9],
    [9,8],[10,8],[11,8],[12,8],[13,8],[14,8],
    [14,7],[14,6],
    [13,6],[12,6],[11,6],[10,6],[9,6],
    [8,5],[8,4],[8,3],[8,2],[8,1],[8,0],
    [7,0],[6,0]
  ];

  const HOME_STRETCH = {
    red:    [[7,1],[7,2],[7,3],[7,4],[7,5]],
    green:  [[1,7],[2,7],[3,7],[4,7],[5,7]],
    yellow: [[7,13],[7,12],[7,11],[7,10],[7,9]],
    blue:   [[13,7],[12,7],[11,7],[10,7],[9,7]]
  };

  const START_OFFSETS = { red: 0, green: 13, yellow: 26, blue: 39 };
  const SAFE_INDICES = new Set([0, 8, 13, 21, 26, 34, 39, 47]);

  // 3x3 grid pip positions for values 1..6
  const PIP_MAP = {
    1: [4],
    2: [2, 6],
    3: [2, 4, 6],
    4: [0, 2, 6, 8],
    5: [0, 2, 4, 6, 8],
    6: [0, 2, 3, 5, 6, 8]
  };

  // State
  let players = [];
  let currentTurn = 0;
  let diceValue = null;
  let consecutiveSixes = 0;
  let phase = 'SETUP'; // SETUP | WAIT_ROLL | ANIMATING | SELECT_TOKEN | GAME_OVER
  let difficulty = 'medium';
  let winners = [];
  let lastSnapshot = null;
  let cellMap = {};
  let yardSlotMap = {};

  // DOM
  const boardEl = document.getElementById('board');
  const diceBtn = document.getElementById('diceBtn');
  const pipEls = Array.from(document.querySelectorAll('.pip'));
  const rollBtn = document.getElementById('rollBtn');
  const undoBtn = document.getElementById('undoBtn');
  const statusEl = document.getElementById('turnStatus');
  const playerListEl = document.getElementById('playerList');
  const logFeedEl = document.getElementById('logFeed');
  const setupModal = document.getElementById('setupModal');
  const winnerBanner = document.getElementById('winnerBanner');

  function setDicePips(val, isSix = false) {
    const active = PIP_MAP[val] || [];
    pipEls.forEach((pip, idx) => {
      pip.classList.toggle('active', active.includes(idx));
      pip.classList.toggle('red-pip', isSix || val === 1);
    });
  }

  function buildBoardDOM() {
    boardEl.innerHTML = '';
    cellMap = {};
    yardSlotMap = {};

    for (let r = 0; r < 15; r++) {
      for (let c = 0; c < 15; c++) {
        if (r < 6 && c < 6) { if (r === 0 && c === 0) createYard('red'); continue; }
        if (r < 6 && c >= 9) { if (r === 0 && c === 9) createYard('green'); continue; }
        if (r >= 9 && c < 6) { if (r === 9 && c === 0) createYard('blue'); continue; }
        if (r >= 9 && c >= 9) { if (r === 9 && c === 9) createYard('yellow'); continue; }
        if (r >= 6 && r <= 8 && c >= 6 && c <= 8) {
          if (r === 6 && c === 6) {
            const center = document.createElement('div');
            center.className = 'center-home';
            center.innerHTML = '<div class="center-badge">HOME</div>';
            boardEl.appendChild(center);
          }
          continue;
        }

        const cell = document.createElement('div');
        cell.className = 'cell';
        cell.style.gridRow = r + 1;
        cell.style.gridColumn = c + 1;

        if (r === 6 && c === 1) cell.classList.add('bg-red', 'safe-star');
        if (r === 1 && c === 8) cell.classList.add('bg-green', 'safe-star');
        if (r === 8 && c === 13) cell.classList.add('bg-yellow', 'safe-star');
        if (r === 13 && c === 6) cell.classList.add('bg-blue', 'safe-star');

        if (r === 7 && c >= 1 && c <= 5) cell.classList.add('bg-red');
        if (c === 7 && r >= 1 && r <= 5) cell.classList.add('bg-green');
        if (r === 7 && c >= 9 && c <= 13) cell.classList.add('bg-yellow');
        if (c === 7 && r >= 9 && r <= 13) cell.classList.add('bg-blue');

        if ((r === 2 && c === 6) || (r === 6 && c === 12) || (r === 12 && c === 8) || (r === 8 && c === 2)) {
          cell.classList.add('safe-star');
        }

        boardEl.appendChild(cell);
        cellMap[`${r},${c}`] = cell;
      }
    }
    setDicePips(6, true);
  }

  function createYard(color) {
    const yard = document.createElement('div');
    yard.className = `yard yard-${color}`;
    const gridPos = { red: [1, 1], green: [1, 10], blue: [10, 1], yellow: [10, 10] }[color];
    yard.style.gridRow = `${gridPos[0]} / span 6`;
    yard.style.gridColumn = `${gridPos[1]} / span 6`;

    const inner = document.createElement('div');
    inner.className = 'yard-inner';
    yardSlotMap[color] = [];
    for (let i = 0; i < 4; i++) {
      const slot = document.createElement('div');
      slot.className = 'yard-slot';
      inner.appendChild(slot);
      yardSlotMap[color].push(slot);
    }
    yard.appendChild(inner);
    boardEl.appendChild(yard);
  }

  function addLog(msg, color = '#64748b') {
    const item = document.createElement('div');
    item.className = 'log-item';
    item.style.borderLeftColor = color;
    item.textContent = msg;
    logFeedEl.prepend(item);
  }

  function getGlobalIndex(color, step) {
    if (step < 0 || step > 50) return -1;
    return (START_OFFSETS[color] + step) % 52;
  }

  function getCoordsForToken(color, step) {
    if (step < 0 || step >= 56) return null;
    if (step <= 50) return MAIN_TRACK[getGlobalIndex(color, step)];
    return HOME_STRETCH[color][step - 51];
  }

  function renderTokens(movableIndices = []) {
    document.querySelectorAll('.token').forEach(el => el.remove());
    const cellOccupancy = {};

    players.forEach((p, pIdx) => {
      p.tokens.forEach((step, tIdx) => {
        if (step === 56) return;
        const tokenEl = document.createElement('div');
        tokenEl.className = `token token-${p.color}`;

        if (pIdx === currentTurn && phase === 'SELECT_TOKEN' && movableIndices.includes(tIdx)) {
          tokenEl.classList.add('movable');
          tokenEl.onclick = () => executeMove(tIdx);
        }

        if (step === -1) {
          yardSlotMap[p.color][tIdx].appendChild(tokenEl);
        } else {
          const [r, c] = getCoordsForToken(p.color, step);
          const key = `${r},${c}`;
          if (!cellOccupancy[key]) cellOccupancy[key] = [];
          cellOccupancy[key].push(tokenEl);
          cellMap[key].appendChild(tokenEl);
        }
      });
    });

    Object.values(cellOccupancy).forEach(list => {
      if (list.length > 1) {
        list.forEach((el, i) => {
          if (i < 4) el.classList.add(`cluster-${i + 1}`);
        });
      }
    });
  }

  function renderPlayers() {
    playerListEl.innerHTML = '';
    players.forEach((p, idx) => {
      const homeCount = p.tokens.filter(s => s === 56).length;
      const row = document.createElement('div');
      row.className = `player-row ${idx === currentTurn && phase !== 'GAME_OVER' ? 'active' : ''}`;
      const rankIdx = winners.indexOf(p.color);
      const statusText = rankIdx !== -1 ? `🏆 #${rankIdx + 1}` : `${homeCount}/4 Home`;

      row.innerHTML = `
        <div class="p-info">
          <div class="p-dot" style="background: var(--${p.color})"></div>
          <span class="p-name">${p.name}</span>
          <span class="p-badge ${p.isCPU ? 'cpu' : 'human'}">${p.isCPU ? 'CPU' : 'Human'}</span>
        </div>
        <span class="p-score">${statusText}</span>
      `;
      playerListEl.appendChild(row);
    });
    undoBtn.disabled = !lastSnapshot || phase === 'ANIMATING' || phase === 'GAME_OVER';
  }

  function showWinnerScreen() {
    const champ = players.find(p => p.color === winners[0]);
    document.getElementById('winnerTitle').textContent = `${champ.name} Wins!`;
    const orderText = winners.map((col, i) => `#${i + 1} ${players.find(p => p.color === col).name}`).join(' • ');
    document.getElementById('winnerSub').textContent = orderText;
    winnerBanner.classList.remove('hidden');
  }

  function getMovableTokens(player, roll) {
    const valid = [];
    player.tokens.forEach((step, idx) => {
      if (step === -1 && roll === 6) valid.push(idx);
      else if (step >= 0 && step + roll <= 56) valid.push(idx);
    });
    return valid;
  }

  function startTurn() {
    if (winners.length >= 3) {
      phase = 'GAME_OVER';
      statusEl.textContent = `Match Complete!`;
      rollBtn.disabled = true;
      diceBtn.disabled = true;
      renderPlayers();
      showWinnerScreen();
      return;
    }

    const p = players[currentTurn];
    if (winners.includes(p.color)) {
      nextPlayer();
      return;
    }

    phase = 'WAIT_ROLL';
    diceValue = null;
    renderPlayers();
    renderTokens();

    if (p.isCPU) {
      rollBtn.disabled = true;
      diceBtn.disabled = true;
      statusEl.textContent = `${p.name} (CPU) rolling...`;
      setTimeout(handleRoll, delay(620));
    } else {
      rollBtn.disabled = false;
      diceBtn.disabled = false;
      statusEl.textContent = `${p.name}'s turn — Roll dice or press Space`;
    }
  }

  function nextPlayer() {
    consecutiveSixes = 0;
    currentTurn = (currentTurn + 1) % 4;
    startTurn();
  }

  function handleRoll() {
    if (phase !== 'WAIT_ROLL') return;
    phase = 'ANIMATING';
    rollBtn.disabled = true;
    diceBtn.disabled = true;
    undoBtn.disabled = true;
    diceBtn.classList.add('rolling');
    sfx.roll();

    let ticks = 0;
    const anim = setInterval(() => {
      setDicePips(Math.floor(Math.random() * 6) + 1, false);
      ticks++;
      if (ticks >= 8) {
        clearInterval(anim);
        diceBtn.classList.remove('rolling');
        finalizeRoll();
      }
    }, delay(55));
  }

  function finalizeRoll() {
    const p = players[currentTurn];
    diceValue = Math.floor(Math.random() * 6) + 1;
    setDicePips(diceValue, diceValue === 6);

    if (diceValue === 6) {
      consecutiveSixes++;
      if (consecutiveSixes === 3) {
        addLog(`${p.name} rolled three 6s! Turn forfeited.`, `var(--${p.color})`);
        statusEl.textContent = `Three 6s! ${p.name} forfeits turn.`;
        setTimeout(nextPlayer, delay(900));
        return;
      }
    } else {
      consecutiveSixes = 0;
    }

    const movable = getMovableTokens(p, diceValue);
    addLog(`${p.name} rolled ${diceValue}.`, `var(--${p.color})`);

    if (movable.length === 0) {
      statusEl.textContent = `${p.name} rolled ${diceValue} — No valid move.`;
      setTimeout(() => {
        if (diceValue === 6) startTurn();
        else nextPlayer();
      }, delay(800));
      return;
    }

    phase = 'SELECT_TOKEN';
    if (p.isCPU) {
      statusEl.textContent = `${p.name} (CPU) choosing token...`;
      const chosenIdx = chooseCPUToken(p, movable, diceValue);
      setTimeout(() => executeMove(chosenIdx), delay(460));
    } else if (movable.length === 1) {
      statusEl.textContent = `Moving only valid token...`;
      setTimeout(() => executeMove(movable[0]), delay(300));
    } else {
      statusEl.textContent = `${p.name}: Tap a glowing token (+${diceValue})`;
      renderTokens(movable);
    }
  }

  function chooseCPUToken(player, movable, roll) {
    if (difficulty === 'easy') {
      return movable[Math.floor(Math.random() * movable.length)];
    }

    let bestToken = movable[0];
    let bestScore = -9999;

    movable.forEach(tIdx => {
      const currStep = player.tokens[tIdx];
      const nextStep = currStep === -1 ? 0 : currStep + roll;
      let score = 0;

      if (nextStep === 56) score += 130;
      if (currStep === -1) score += (difficulty === 'hard' ? 90 : 70);

      if (nextStep >= 0 && nextStep <= 50) {
        const gIdx = getGlobalIndex(player.color, nextStep);
        if (!SAFE_INDICES.has(gIdx)) {
          const hits = countOpponentsAtGlobal(player.color, gIdx);
          if (hits > 0) score += (difficulty === 'hard' ? 150 : 110) * hits;
        } else {
          score += 48;
        }
      }

      if (currStep <= 50 && nextStep > 50) score += 80;

      if (difficulty === 'hard' && currStep >= 0 && currStep <= 50) {
        const currGlobal = getGlobalIndex(player.color, currStep);
        if (!SAFE_INDICES.has(currGlobal) && isThreatened(player.color, currGlobal)) {
          score += 65;
        }
        if (nextStep <= 50) {
          const nextGlobal = getGlobalIndex(player.color, nextStep);
          if (!SAFE_INDICES.has(nextGlobal) && isThreatened(player.color, nextGlobal)) {
            score -= 60;
          }
        }
      }

      score += nextStep * 0.45;
      if (score > bestScore) {
        bestScore = score;
        bestToken = tIdx;
      }
    });

    return bestToken;
  }

  function countOpponentsAtGlobal(myColor, globalIdx) {
    let count = 0;
    players.forEach(p => {
      if (p.color === myColor) return;
      p.tokens.forEach(s => {
        if (s >= 0 && s <= 50 && getGlobalIndex(p.color, s) === globalIdx) count++;
      });
    });
    return count;
  }

  function isThreatened(myColor, globalIdx) {
    for (const p of players) {
      if (p.color === myColor) continue;
      for (const s of p.tokens) {
        if (s >= 0 && s <= 50) {
          const oppG = getGlobalIndex(p.color, s);
          const dist = (globalIdx - oppG + 52) % 52;
          if (dist >= 1 && dist <= 6) return true;
        }
      }
    }
    return false;
  }

  function executeMove(tokenIdx) {
    if (phase !== 'SELECT_TOKEN') return;
    const p = players[currentTurn];

    // Save undo snapshot for human players
    if (!p.isCPU) {
      lastSnapshot = {
        players: players.map(pl => ({ ...pl, tokens: [...pl.tokens] })),
        currentTurn,
        diceValue,
        consecutiveSixes,
        winners: [...winners]
      };
    }

    phase = 'ANIMATING';
    const startStep = p.tokens[tokenIdx];

    if (startStep === -1) {
      p.tokens[tokenIdx] = 0;
      sfx.deploy();
      renderTokens();
      addLog(`${p.name} deployed a token!`, `var(--${p.color})`);
      setTimeout(() => afterMove(tokenIdx, false), delay(280));
      return;
    }

    let stepsRemaining = diceValue;
    const hop = setInterval(() => {
      p.tokens[tokenIdx]++;
      stepsRemaining--;
      sfx.step();
      renderTokens();

      if (stepsRemaining <= 0) {
        clearInterval(hop);
        resolveLanding(tokenIdx);
      }
    }, delay(145));
  }

  function resolveLanding(tokenIdx) {
    const p = players[currentTurn];
    const finalStep = p.tokens[tokenIdx];
    let bonusRoll = false;

    if (finalStep === 56) {
      sfx.home();
      bonusRoll = true;
      addLog(`${p.name} brought a token HOME! (+Bonus)`, `var(--${p.color})`);
      if (p.tokens.every(s => s === 56) && !winners.includes(p.color)) {
        winners.push(p.color);
        sfx.win();
        addLog(`🏆 ${p.name} finished #${winners.length}!`, `var(--${p.color})`);
      }
    } else if (finalStep >= 0 && finalStep <= 50) {
      const gIdx = getGlobalIndex(p.color, finalStep);
      if (!SAFE_INDICES.has(gIdx)) {
        players.forEach(opp => {
          if (opp.color === p.color) return;
          opp.tokens.forEach((oppStep, idx) => {
            if (oppStep >= 0 && oppStep <= 50 && getGlobalIndex(opp.color, oppStep) === gIdx) {
              opp.tokens[idx] = -1;
              bonusRoll = true;
              sfx.capture();
              addLog(`💥 ${p.name} captured ${opp.name}! (+Bonus)`, `var(--${p.color})`);
            }
          });
        });
      }
    }

    renderTokens();
    renderPlayers();
    setTimeout(() => afterMove(tokenIdx, bonusRoll), delay(250));
  }

  function afterMove(tokenIdx, bonusRoll) {
    const p = players[currentTurn];
    if (winners.includes(p.color)) {
      nextPlayer();
      return;
    }
    if (diceValue === 6 || bonusRoll) {
      startTurn();
    } else {
      nextPlayer();
    }
  }

  function startNewMatch() {
    const preset = document.getElementById('seatPreset').value;
    const p1Name = document.getElementById('p1Name').value.trim() || 'Abuzar';
    const p2Name = document.getElementById('p2Name').value.trim() || 'Player 2';
    difficulty = document.getElementById('aiDifficulty').value;

    document.getElementById('diffBadge').textContent =
      difficulty.charAt(0).toUpperCase() + difficulty.slice(1) + ' AI';

    if (preset === 'diag') {
      players = [
        { color: 'red', name: p1Name, isCPU: false, tokens: [-1, -1, -1, -1] },
        { color: 'green', name: 'CPU Green', isCPU: true, tokens: [-1, -1, -1, -1] },
        { color: 'yellow', name: p2Name, isCPU: false, tokens: [-1, -1, -1, -1] },
        { color: 'blue', name: 'CPU Blue', isCPU: true, tokens: [-1, -1, -1, -1] }
      ];
    } else {
      players = [
        { color: 'red', name: p1Name, isCPU: false, tokens: [-1, -1, -1, -1] },
        { color: 'green', name: p2Name, isCPU: false, tokens: [-1, -1, -1, -1] },
        { color: 'yellow', name: 'CPU Yellow', isCPU: true, tokens: [-1, -1, -1, -1] },
        { color: 'blue', name: 'CPU Blue', isCPU: true, tokens: [-1, -1, -1, -1] }
      ];
    }

    winners = [];
    currentTurn = 0;
    consecutiveSixes = 0;
    lastSnapshot = null;
    logFeedEl.innerHTML = '';
    winnerBanner.classList.add('hidden');
    setupModal.classList.add('hidden');

    addLog(`Match started (${difficulty.toUpperCase()} AI).`, '#38bdf8');
    startTurn();
  }

  // Event Bindings
  document.getElementById('seatPreset').addEventListener('change', (e) => {
    const isDiag = e.target.value === 'diag';
    document.getElementById('p1Label').textContent = 'Player 1 (Red)';
    document.getElementById('p2Label').textContent = isDiag ? 'Player 2 (Yellow)' : 'Player 2 (Green)';
  });

  document.getElementById('startMatchBtn').addEventListener('click', startNewMatch);
  document.getElementById('playAgainBtn').addEventListener('click', startNewMatch);
  document.getElementById('bannerSetupBtn').addEventListener('click', () => {
    winnerBanner.classList.add('hidden');
    setupModal.classList.remove('hidden');
  });
  document.getElementById('openSetupBtn').addEventListener('click', () => setupModal.classList.remove('hidden'));

  document.getElementById('speedToggle').addEventListener('click', (e) => {
    fastMode = !fastMode;
    e.target.textContent = fastMode ? '⚡ 2x' : '⚡ 1x';
  });

  document.getElementById('soundToggle').addEventListener('click', (e) => {
    soundEnabled = !soundEnabled;
    e.target.textContent = soundEnabled ? '🔊' : '🔇';
  });

  undoBtn.addEventListener('click', () => {
    if (!lastSnapshot || phase === 'ANIMATING') return;
    players = lastSnapshot.players;
    currentTurn = lastSnapshot.currentTurn;
    diceValue = lastSnapshot.diceValue;
    consecutiveSixes = lastSnapshot.consecutiveSixes;
    winners = lastSnapshot.winners;
    lastSnapshot = null;
    phase = 'SELECT_TOKEN';
    const movable = getMovableTokens(players[currentTurn], diceValue);
    renderPlayers();
    renderTokens(movable);
    statusEl.textContent = `Undid move — Tap a token (+${diceValue})`;
  });

  rollBtn.addEventListener('click', handleRoll);
  diceBtn.addEventListener('click', handleRoll);

  document.addEventListener('keydown', (e) => {
    if (e.code === 'Space' && phase === 'WAIT_ROLL' && !players[currentTurn]?.isCPU) {
      e.preventDefault();
      handleRoll();
    }
  });

  buildBoardDOM();
})();
</script>
</body>
</html>
"""

components.html(LUDO_HTML, height=690, scrolling=False)
