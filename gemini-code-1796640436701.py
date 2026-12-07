import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="ABUZAR - 4-Player Ludo",
    page_icon="🎲",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Custom CSS for the big "ABUZAR" main screen header and clean layout
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.2rem;
            padding-bottom: 1rem;
            max-width: 1200px;
        }
        .abuzar-hero {
            text-align: center;
            margin-bottom: 0.75rem;
            padding: 0.6rem 1rem;
            border-radius: 16px;
            background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
            border: 1px solid rgba(255, 255, 255, 0.12);
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.25);
        }
        .abuzar-title {
            font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
            font-size: clamp(3rem, 7vw, 5.2rem);
            font-weight: 900;
            letter-spacing: 0.22em;
            margin: 0;
            line-height: 1.05;
            background: linear-gradient(90deg, #ef4444, #22c55e, #eab308, #3b82f6);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-transform: uppercase;
        }
        .abuzar-subtitle {
            color: #94a3b8;
            font-size: 0.95rem;
            letter-spacing: 0.14em;
            text-transform: uppercase;
            margin-top: 0.25rem;
            font-weight: 600;
        }
    </style>
    <div class="abuzar-hero">
        <h1 class="abuzar-title">ABUZAR</h1>
        <div class="abuzar-subtitle">4-Player Ludo Arena &bull; 2 Physical Players vs 2 CPU</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Complete interactive HTML/CSS/JS Ludo application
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
    --red-dark: #b91c1c;
    --red-light: #fee2e2;
    --green: #22c55e;
    --green-dark: #15803d;
    --green-light: #dcfce7;
    --yellow: #eab308;
    --yellow-dark: #a16207;
    --yellow-light: #fef9c3;
    --blue: #3b82f6;
    --blue-dark: #1d4ed8;
    --blue-light: #dbeafe;
    --bg: #0f172a;
    --panel: #1e293b;
    --border: rgba(255, 255, 255, 0.12);
    --text: #f8fafc;
    --muted: #94a3b8;
  }

  * { box-sizing: border-box; margin: 0; padding: 0; user-select: none; }

  body {
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    background: var(--bg);
    color: var(--text);
    display: flex;
    justify-content: center;
    align-items: flex-start;
    min-height: 100vh;
    padding: 10px;
  }

  .app-shell {
    display: grid;
    grid-template-columns: minmax(320px, 580px) 320px;
    gap: 18px;
    width: 100%;
    max-width: 930px;
    align-items: start;
  }

  @media (max-width: 880px) {
    .app-shell {
      grid-template-columns: 1fr;
      max-width: 560px;
    }
  }

  /* Board Wrapper */
  .board-card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 12px;
    box-shadow: 0 18px 40px rgba(0,0,0,0.4);
    position: relative;
  }

  .board {
    display: grid;
    grid-template-columns: repeat(15, 1fr);
    grid-template-rows: repeat(15, 1fr);
    aspect-ratio: 1 / 1;
    width: 100%;
    background: #ffffff;
    border: 3px solid #334155;
    border-radius: 10px;
    overflow: hidden;
    position: relative;
  }

  .cell {
    border: 0.5px solid #cbd5e1;
    position: relative;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 13px;
  }

  /* Colored Yards */
  .yard {
    grid-column: span 6;
    grid-row: span 6;
    padding: 14%;
    display: flex;
    justify-content: center;
    align-items: center;
    border: 1px solid rgba(0,0,0,0.15);
  }
  .yard-red { background: var(--red); }
  .yard-green { background: var(--green); }
  .yard-yellow { background: var(--yellow); }
  .yard-blue { background: var(--blue); }

  .yard-inner {
    background: #ffffff;
    width: 100%;
    height: 100%;
    border-radius: 14px;
    display: grid;
    grid-template-columns: 1fr 1fr;
    grid-template-rows: 1fr 1fr;
    gap: 14%;
    padding: 14%;
    box-shadow: inset 0 2px 8px rgba(0,0,0,0.12);
  }

  .yard-slot {
    border-radius: 50%;
    position: relative;
    display: flex;
    justify-content: center;
    align-items: center;
  }
  .yard-red .yard-slot { background: var(--red-light); border: 2px solid var(--red); }
  .yard-green .yard-slot { background: var(--green-light); border: 2px solid var(--green); }
  .yard-yellow .yard-slot { background: var(--yellow-light); border: 2px solid var(--yellow); }
  .yard-blue .yard-slot { background: var(--blue-light); border: 2px solid var(--blue); }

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
    border: 1px solid #475569;
  }

  .center-badge {
    position: absolute;
    inset: 22%;
    background: #0f172a;
    color: #fff;
    border-radius: 50%;
    display: flex;
    justify-content: center;
    align-items: center;
    font-weight: 800;
    font-size: 9px;
    letter-spacing: 0.08em;
    border: 2px solid #fff;
    box-shadow: 0 2px 6px rgba(0,0,0,0.4);
  }

  /* Track Colors */
  .bg-red { background: var(--red); }
  .bg-green { background: var(--green); }
  .bg-yellow { background: var(--yellow); }
  .bg-blue { background: var(--blue); }

  .safe-star::after {
    content: "★";
    color: rgba(15, 23, 42, 0.35);
    font-size: 15px;
    font-weight: bold;
    pointer-events: none;
  }
  .bg-red.safe-star::after,
  .bg-green.safe-star::after,
  .bg-blue.safe-star::after {
    color: rgba(255, 255, 255, 0.85);
  }

  /* Tokens */
  .token {
    width: 74%;
    height: 74%;
    max-width: 26px;
    max-height: 26px;
    border-radius: 50%;
    border: 2.5px solid #ffffff;
    box-shadow: 0 3px 6px rgba(0,0,0,0.45), inset 0 -2px 4px rgba(0,0,0,0.25);
    position: absolute;
    transition: transform 0.18s ease, box-shadow 0.18s ease;
    z-index: 10;
    display: flex;
    justify-content: center;
    align-items: center;
  }

  .token::after {
    content: "";
    width: 42%;
    height: 42%;
    border-radius: 50%;
    background: rgba(255,255,255,0.45);
  }

  .token-red { background: radial-gradient(circle at 30% 30%, #f87171, var(--red-dark)); }
  .token-green { background: radial-gradient(circle at 30% 30%, #4ade80, var(--green-dark)); }
  .token-yellow { background: radial-gradient(circle at 30% 30%, #facc15, var(--yellow-dark)); }
  .token-blue { background: radial-gradient(circle at 30% 30%, #60a5fa, var(--blue-dark)); }

  .token.movable {
    cursor: pointer;
    animation: pulseToken 0.85s infinite alternate;
    z-index: 25;
  }

  @keyframes pulseToken {
    from { transform: scale(1.05); box-shadow: 0 0 0 3px #fff, 0 0 12px #0f172a; }
    to { transform: scale(1.26); box-shadow: 0 0 0 4px #fef08a, 0 0 18px #f59e0b; }
  }

  /* Multi-token clustering offsets */
  .cluster-1 { transform: translate(-22%, -22%) scale(0.82); }
  .cluster-2 { transform: translate(22%, -22%) scale(0.82); }
  .cluster-3 { transform: translate(-22%, 22%) scale(0.82); }
  .cluster-4 { transform: translate(22%, 22%) scale(0.82); }

  /* Side Control Panel */
  .side-panel {
    display: flex;
    flex-direction: column;
    gap: 12px;
  }

  .card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 14px;
    box-shadow: 0 10px 25px rgba(0,0,0,0.25);
  }

  .card-title {
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--muted);
    font-weight: 700;
    margin-bottom: 10px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }

  .player-list {
    display: flex;
    flex-direction: column;
    gap: 8px;
  }

  .player-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 8px 10px;
    border-radius: 10px;
    background: rgba(15, 23, 42, 0.55);
    border: 1.5px solid transparent;
    transition: all 0.2s ease;
  }

  .player-row.active {
    background: rgba(30, 41, 59, 0.95);
    border-color: #f8fafc;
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
  }

  .p-name {
    font-weight: 700;
    font-size: 14px;
  }

  .p-badge {
    font-size: 10px;
    padding: 2px 6px;
    border-radius: 6px;
    font-weight: 700;
    text-transform: uppercase;
    background: rgba(255,255,255,0.1);
    color: #cbd5e1;
  }

  .p-badge.human { background: rgba(56, 189, 248, 0.2); color: #7dd3fc; }
  .p-badge.cpu { background: rgba(168, 85, 247, 0.2); color: #d8b4fe; }

  .p-score {
    font-size: 12px;
    font-weight: 700;
    color: var(--muted);
  }

  /* Dice Box */
  .dice-area {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
  }

  .dice-box {
    width: 68px;
    height: 68px;
    background: #ffffff;
    color: #0f172a;
    border-radius: 14px;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 34px;
    font-weight: 900;
    box-shadow: 0 6px 16px rgba(0,0,0,0.4), inset 0 -4px 0 #cbd5e1;
    transition: transform 0.15s ease;
  }

  .dice-box.rolling {
    animation: shakeDice 0.35s infinite;
  }

  @keyframes shakeDice {
    0% { transform: rotate(0deg) scale(1.05); }
    25% { transform: rotate(-14deg) scale(1.1); }
    50% { transform: rotate(14deg) scale(1.05); }
    75% { transform: rotate(-10deg) scale(1.1); }
    100% { transform: rotate(0deg) scale(1.05); }
  }

  .turn-controls {
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 6px;
  }

  .turn-status {
    font-size: 13px;
    font-weight: 600;
    color: #e2e8f0;
    line-height: 1.3;
  }

  .btn {
    padding: 10px 14px;
    border: none;
    border-radius: 10px;
    font-weight: 800;
    font-size: 14px;
    cursor: pointer;
    transition: all 0.15s ease;
    text-transform: uppercase;
    letter-spacing: 0.05em;
  }

  .btn-primary {
    background: linear-gradient(135deg, #3b82f6, #2563eb);
    color: #fff;
    box-shadow: 0 4px 12px rgba(37, 99, 235, 0.4);
  }
  .btn-primary:hover:not(:disabled) { transform: translateY(-1px); filter: brightness(1.08); }
  .btn-primary:disabled { opacity: 0.45; cursor: not-allowed; }

  .btn-secondary {
    background: rgba(255,255,255,0.08);
    color: #e2e8f0;
    font-size: 11px;
    padding: 6px 10px;
  }
  .btn-secondary:hover { background: rgba(255,255,255,0.15); }

  /* Feed */
  .log-feed {
    height: 120px;
    overflow-y: auto;
    font-size: 12px;
    display: flex;
    flex-direction: column;
    gap: 5px;
    padding-right: 4px;
  }
  .log-item {
    padding: 4px 8px;
    border-radius: 6px;
    background: rgba(15, 23, 42, 0.5);
    color: #cbd5e1;
    border-left: 3px solid #64748b;
  }

  /* Setup Modal */
  .modal-backdrop {
    position: fixed;
    inset: 0;
    background: rgba(2, 6, 23, 0.85);
    backdrop-filter: blur(6px);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 100;
    padding: 16px;
  }

  .modal {
    background: #1e293b;
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 20px;
    padding: 22px;
    width: 100%;
    max-width: 440px;
    box-shadow: 0 25px 50px rgba(0,0,0,0.6);
  }

  .modal h2 {
    font-size: 20px;
    margin-bottom: 4px;
    font-weight: 800;
  }
  .modal p {
    font-size: 13px;
    color: var(--muted);
    margin-bottom: 16px;
  }

  .form-group {
    margin-bottom: 12px;
  }
  .form-group label {
    display: block;
    font-size: 12px;
    font-weight: 700;
    color: #cbd5e1;
    margin-bottom: 5px;
    text-transform: uppercase;
  }

  select, input[type="text"] {
    width: 100%;
    padding: 9px 11px;
    border-radius: 9px;
    border: 1px solid rgba(255,255,255,0.18);
    background: #0f172a;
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
  </div>

  <!-- Right Control Panel -->
  <div class="side-panel">
    <div class="card">
      <div class="card-title">
        <span>Match Controls</span>
        <div style="display:flex; gap:6px;">
          <button id="soundToggle" class="btn btn-secondary">🔊 On</button>
          <button id="openSetupBtn" class="btn btn-secondary">⚙ Setup</button>
        </div>
      </div>
      <div class="dice-area">
        <div id="diceDisplay" class="dice-box">🎲</div>
        <div class="turn-controls">
          <div id="turnStatus" class="turn-status">Configure match to start</div>
          <button id="rollBtn" class="btn btn-primary" disabled>Roll Dice</button>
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
    <p>2 Physical Players vs 2 CPU Automatic Players</p>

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
      <label>CPU AI Difficulty Level</label>
      <select id="aiDifficulty">
        <option value="easy">Easy — Casual &amp; Random Moves</option>
        <option value="medium" selected>Medium — Tactical Captures &amp; Safe Zones</option>
        <option value="hard">Hard — Aggressive Threat Analysis &amp; Home Rush</option>
      </select>
    </div>

    <button id="startMatchBtn" class="btn btn-primary" style="width:100%; margin-top:6px;">
      Start Match
    </button>
  </div>
</div>

<script>
(() => {
  // --- Web Audio Synthesizer ---
  let soundEnabled = true;
  const audioCtx = new (window.AudioContext || window.webkitAudioContext)();

  function playTone(freq, type = 'sine', duration = 0.1, vol = 0.15) {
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
    roll: () => playTone(320, 'triangle', 0.08, 0.12),
    step: () => playTone(520, 'sine', 0.06, 0.1),
    deploy: () => { playTone(440, 'sine', 0.1); setTimeout(() => playTone(660, 'sine', 0.15), 90); },
    capture: () => { playTone(220, 'sawtooth', 0.14, 0.18); setTimeout(() => playTone(150, 'sawtooth', 0.2, 0.18), 110); },
    home: () => { [523, 659, 784].forEach((f, i) => setTimeout(() => playTone(f, 'triangle', 0.16, 0.15), i * 80)); },
    win: () => { [523, 659, 784, 1046].forEach((f, i) => setTimeout(() => playTone(f, 'triangle', 0.25, 0.2), i * 110)); }
  };

  // --- Board Coordinates (15x15) ---
  // Standard 52-step clockwise outer loop starting at Red's deploy square (row 6, col 1)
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

  // Home stretches (5 steps before center 57)
  const HOME_STRETCH = {
    red:    [[7,1],[7,2],[7,3],[7,4],[7,5]],
    green:  [[1,7],[2,7],[3,7],[4,7],[5,7]],
    yellow: [[7,13],[7,12],[7,11],[7,10],[7,9]],
    blue:   [[13,7],[12,7],[11,7],[10,7],[9,7]]
  };

  const START_OFFSETS = { red: 0, green: 13, yellow: 26, blue: 39 };
  const SAFE_INDICES = new Set([0, 8, 13, 21, 26, 34, 39, 47]);
  const COLORS = ['red', 'green', 'yellow', 'blue'];
  const COLOR_LABELS = { red: 'Red', green: 'Green', yellow: 'Yellow', blue: 'Blue' };
  const DICE_FACES = ['⚀', '⚁', '⚂', '⚃', '⚄', '⚅'];

  // Game State
  let players = [];
  let currentTurn = 0;
  let diceValue = null;
  let consecutiveSixes = 0;
  let phase = 'SETUP'; // SETUP | WAIT_ROLL | ANIMATING | SELECT_TOKEN | GAME_OVER
  let difficulty = 'medium';
  let winners = [];
  let cellMap = {};
  let yardSlotMap = {};

  // DOM Elements
  const boardEl = document.getElementById('board');
  const diceEl = document.getElementById('diceDisplay');
  const rollBtn = document.getElementById('rollBtn');
  const statusEl = document.getElementById('turnStatus');
  const playerListEl = document.getElementById('playerList');
  const logFeedEl = document.getElementById('logFeed');
  const setupModal = document.getElementById('setupModal');

  // --- Build 15x15 Grid ---
  function buildBoardDOM() {
    boardEl.innerHTML = '';
    cellMap = {};
    yardSlotMap = {};

    const yardPositions = {
      red: { r: 0, c: 0 },
      green: { r: 0, c: 9 },
      blue: { r: 9, c: 0 },
      yellow: { r: 9, c: 9 }
    };

    for (let r = 0; r < 15; r++) {
      for (let c = 0; c < 15; c++) {
        // Check Yards (6x6 corners)
        if (r < 6 && c < 6) {
          if (r === 0 && c === 0) createYard('red');
          continue;
        }
        if (r < 6 && c >= 9) {
          if (r === 0 && c === 9) createYard('green');
          continue;
        }
        if (r >= 9 && c < 6) {
          if (r === 9 && c === 0) createYard('blue');
          continue;
        }
        if (r >= 9 && c >= 9) {
          if (r === 9 && c === 9) createYard('yellow');
          continue;
        }
        // Check Center Home (3x3)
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

        // Color start squares & home stretches
        if (r === 6 && c === 1) cell.classList.add('bg-red', 'safe-star');
        if (r === 1 && c === 8) cell.classList.add('bg-green', 'safe-star');
        if (r === 8 && c === 13) cell.classList.add('bg-yellow', 'safe-star');
        if (r === 13 && c === 6) cell.classList.add('bg-blue', 'safe-star');

        if (r === 7 && c >= 1 && c <= 5) cell.classList.add('bg-red');
        if (c === 7 && r >= 1 && r <= 5) cell.classList.add('bg-green');
        if (r === 7 && c >= 9 && c <= 13) cell.classList.add('bg-yellow');
        if (c === 7 && r >= 9 && r <= 13) cell.classList.add('bg-blue');

        // Star safe squares
        if ((r === 2 && c === 6) || (r === 6 && c === 12) || (r === 12 && c === 8) || (r === 8 && c === 2)) {
          cell.classList.add('safe-star');
        }

        boardEl.appendChild(cell);
        cellMap[`${r},${c}`] = cell;
      }
    }
  }

  function createYard(color) {
    const yard = document.createElement('div');
    yard.className = `yard yard-${color}`;
    const gridPos = {
      red: [1, 1],
      green: [1, 10],
      blue: [10, 1],
      yellow: [10, 10]
    }[color];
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

  // --- Helpers ---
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
    if (step <= 50) {
      const idx = getGlobalIndex(color, step);
      return MAIN_TRACK[idx];
    }
    return HOME_STRETCH[color][step - 51];
  }

  // --- Render Tokens & UI ---
  function renderTokens(movableIndices = []) {
    document.querySelectorAll('.token').forEach(el => el.remove());

    const cellOccupancy = {};
    const activePlayer = players[currentTurn];

    players.forEach((p, pIdx) => {
      p.tokens.forEach((step, tIdx) => {
        if (step === 56) return; // Finished in home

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

    // Apply cluster offsets when multiple tokens share a tile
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
  }

  // --- Core Turn & Rule Engine ---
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
      statusEl.textContent = `Match Over! Winner: ${players.find(p => p.color === winners[0]).name}`;
      rollBtn.disabled = true;
      renderPlayers();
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
      statusEl.textContent = `${p.name} (CPU) is thinking...`;
      setTimeout(handleRoll, 650);
    } else {
      rollBtn.disabled = false;
      statusEl.textContent = `${p.name}'s turn — Roll the dice!`;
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
    diceEl.classList.add('rolling');
    sfx.roll();

    let ticks = 0;
    const anim = setInterval(() => {
      diceEl.textContent = DICE_FACES[Math.floor(Math.random() * 6)];
      ticks++;
      if (ticks >= 7) {
        clearInterval(anim);
        diceEl.classList.remove('rolling');
        finalizeRoll();
      }
    }, 55);
  }

  function finalizeRoll() {
    const p = players[currentTurn];
    diceValue = Math.floor(Math.random() * 6) + 1;
    diceEl.textContent = DICE_FACES[diceValue - 1];

    if (diceValue === 6) {
      consecutiveSixes++;
      if (consecutiveSixes === 3) {
        addLog(`${p.name} rolled three 6s in a row! Turn forfeited.`, `var(--${p.color})`);
        statusEl.textContent = `Three 6s! ${p.name} forfeits turn.`;
        setTimeout(nextPlayer, 950);
        return;
      }
    } else {
      consecutiveSixes = 0;
    }

    const movable = getMovableTokens(p, diceValue);
    addLog(`${p.name} rolled a ${diceValue}.`, `var(--${p.color})`);

    if (movable.length === 0) {
      statusEl.textContent = `${p.name} rolled ${diceValue} — No valid moves.`;
      setTimeout(() => {
        if (diceValue === 6) startTurn();
        else nextPlayer();
      }, 850);
      return;
    }

    phase = 'SELECT_TOKEN';
    if (p.isCPU) {
      statusEl.textContent = `${p.name} (CPU) moving...`;
      const chosenIdx = chooseCPUToken(p, movable, diceValue);
      setTimeout(() => executeMove(chosenIdx), 500);
    } else if (movable.length === 1) {
      statusEl.textContent = `Auto-moving only valid token...`;
      setTimeout(() => executeMove(movable[0]), 350);
    } else {
      statusEl.textContent = `${p.name}: Click a glowing token to move ${diceValue}`;
      renderTokens(movable);
    }
  }

  // --- CPU AI Difficulty Logic ---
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

      // 1. Reaching Home
      if (nextStep === 56) score += 120;

      // 2. Deploying from Yard
      if (currStep === -1) score += (difficulty === 'hard' ? 85 : 65);

      // 3. Capturing opponent
      if (nextStep >= 0 && nextStep <= 50) {
        const gIdx = getGlobalIndex(player.color, nextStep);
        if (!SAFE_INDICES.has(gIdx)) {
          const hits = countOpponentsAtGlobal(player.color, gIdx);
          if (hits > 0) score += (difficulty === 'hard' ? 140 : 100) * hits;
        } else {
          // Landing on safe star
          score += 45;
        }
      }

      // 4. Entering home stretch
      if (currStep <= 50 && nextStep > 50) score += 75;

      // 5. Hard mode threat awareness
      if (difficulty === 'hard' && currStep >= 0 && currStep <= 50) {
        const currGlobal = getGlobalIndex(player.color, currStep);
        if (!SAFE_INDICES.has(currGlobal) && isThreatened(player.color, currGlobal)) {
          score += 60; // Escape danger
        }
        if (nextStep <= 50) {
          const nextGlobal = getGlobalIndex(player.color, nextStep);
          if (!SAFE_INDICES.has(nextGlobal) && isThreatened(player.color, nextGlobal)) {
            score -= 55; // Avoid stepping into danger
          }
        }
      }

      // Slight preference for advancing lead token
      score += nextStep * 0.4;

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

  // --- Step-by-Step Movement & Captures ---
  function executeMove(tokenIdx) {
    if (phase !== 'SELECT_TOKEN') return;
    phase = 'ANIMATING';

    const p = players[currentTurn];
    const startStep = p.tokens[tokenIdx];

    if (startStep === -1) {
      p.tokens[tokenIdx] = 0;
      sfx.deploy();
      renderTokens();
      addLog(`${p.name} deployed a token!`, `var(--${p.color})`);
      setTimeout(() => afterMove(tokenIdx, false), 300);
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
    }, 150);
  }

  function resolveLanding(tokenIdx) {
    const p = players[currentTurn];
    const finalStep = p.tokens[tokenIdx];
    let bonusRoll = false;

    if (finalStep === 56) {
      sfx.home();
      bonusRoll = true;
      addLog(`${p.name} brought a token HOME! (+Bonus Roll)`, `var(--${p.color})`);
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
              addLog(`💥 ${p.name} captured ${opp.name}'s token! (+Bonus Roll)`, `var(--${p.color})`);
            }
          });
        });
      }
    }

    renderTokens();
    renderPlayers();
    setTimeout(() => afterMove(tokenIdx, bonusRoll), 280);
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

  // --- Setup & Event Bindings ---
  document.getElementById('seatPreset').addEventListener('change', (e) => {
    const isDiag = e.target.value === 'diag';
    document.getElementById('p1Label').textContent = 'Player 1 (Red)';
    document.getElementById('p2Label').textContent = isDiag ? 'Player 2 (Yellow)' : 'Player 2 (Green)';
  });

  document.getElementById('startMatchBtn').addEventListener('click', () => {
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
    logFeedEl.innerHTML = '';
    setupModal.classList.add('hidden');

    addLog(`Match started (${difficulty.toUpperCase()} AI). Good luck!`, '#38bdf8');
    startTurn();
  });

  document.getElementById('openSetupBtn').addEventListener('click', () => {
    setupModal.classList.remove('hidden');
  });

  document.getElementById('soundToggle').addEventListener('click', (e) => {
    soundEnabled = !soundEnabled;
    e.target.textContent = soundEnabled ? '🔊 On' : '🔇 Off';
  });

  rollBtn.addEventListener('click', handleRoll);

  // Initialize board grid
  buildBoardDOM();
})();
</script>
</body>
</html>
"""

# Embed the interactive game inside Streamlit
components.html(LUDO_HTML, height=660, scrolling=False)