# PulseArena

**ICPC Esports Telemetry & Scoreboard Freeze Simulator**

**Live Demo:** [https://psrijan1610009-dot.github.io/pulse-arena/](https://psrijan1610009-dot.github.io/pulse-arena/)

PulseArena simulates the dramatic final 60-minute freeze of an ICPC-style programming contest—combining an interactive esports broadcast UI with a live Monte Carlo victory forecaster and a standalone Python CLI benchmark.

## Features

- **Live Broadcast Scoreboard (`index.html`)** — ICPC-style ranking table (solved count DESC, penalty ASC), balloon badges, pending frozen indicators, flip-reveal animations, and live commentary ticker.
- **5,000-Run Monte Carlo Forecast** — Dynamically computes team win probabilities over the remaining unrevealed `pendingQueue` submissions after every reveal step.
- **Step-by-Step Unfreeze & Reset** — Dramatically reveal frozen submissions one by one until final rankings lock at `100.0%`, then reset back to the freeze window anytime.
- **10,000-Run Python CLI Simulator (`simulate_unfreeze.py`)** — Deterministic (`seed=42`) terminal telemetry board stepping through every unfreeze reveal with ASCII win-probability bars.

## Project Structure

```text
pulse-arena/
├── index.html              # Interactive broadcast UI & Monte Carlo engine
├── simulate_unfreeze.py    # 10,000-run Python CLI scoreboard unfreeze demo
└── .gitignore              # Excludes Python cache & IDE files
```

## Quick Start

### Web Broadcast UI
Open `index.html` in your browser, or run a local static server:

```bash
python -m http.server 8000
```

### Python CLI Simulator

```bash
python simulate_unfreeze.py
```

## License

MIT
