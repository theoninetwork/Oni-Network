# Oni Network — Project Context

## What is this

Solana on-chain flow intelligence engine. Reads raw network metrics and assigns a DEMON_LORD → VOID verdict based on smart money activity, whale positioning, routing health, and pulse patterns.

Built for traders who need signal from the network layer — not just price.

## Stack

- **Python 3.10+** — Core engine, 105 tests
- **TypeScript** — CLI oracle client
- **Vue 3** — Real-time flow dashboard
- **FastAPI** — REST oracle (`POST /flow`)
- **Docker** — Container deployment

## Verdicts

| Verdict | Score | Signal |
|---------|-------|--------|
| DEMON_LORD | 90–100 | Maximum flow alignment |
| WARLORD | 75–89 | Strong smart money presence |
| GUARDIAN | 60–74 | Healthy network, stable flow |
| SPIRIT | 40–59 | Mixed signals, watch closely |
| SHADOW | 20–39 | Weak flow, red flags |
| VOID | 0–19 | Dead network or manipulation |

## Core Metrics (0–100)

- **flow_strength** (25%) — Buy/sell ratio, absolute volume, tx velocity
- **whale_signal** (25%) — Smart money ratio, whale wallet density, avg tx size
- **network_activity** (20%) — Wallet engagement, signer diversity, total wallet count
- **routing_health** (20%) — Failed tx ratio, DEX concentration, tx size quality
- **pulse_score** (10%) — 10 pattern checks (buy dominant, sm active, whale present, etc.)

## Key Files

| Path | Role |
|------|------|
| `oni/models.py` | NetworkPulse, OniVerdict, OniMetrics, FlowReport |
| `oni/engine.py` | OniEngine — analyzes a pulse, returns FlowReport |
| `oni/agents/flow_agent.py` | Buy/sell flow scoring |
| `oni/agents/whale_agent.py` | Whale + smart money scoring |
| `oni/analyzers/activity_analyzer.py` | Wallet engagement + signer diversity |
| `oni/analyzers/routing_analyzer.py` | Routing health + flags |
| `oni/analyzers/pulse_analyzer.py` | 10-pattern pulse check |
| `oni/server.py` | FastAPI POST /flow |
| `ts/cli.ts` | TypeScript CLI oracle |
| `dashboard/` | Vue 3 dashboard |

## Running

```bash
pip install -e .
uvicorn oni.server:app --reload
```

## Testing

```bash
pytest tests/ -v            # 105 tests
pytest tests/ --cov=oni     # with coverage
```
