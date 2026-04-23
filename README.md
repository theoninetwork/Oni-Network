<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1a0a2e,100:6b21a8&height=200&section=header&text=ONI%20NETWORK&fontSize=52&fontColor=ffffff&fontAlignY=38&desc=On-Chain%20Flow%20Intelligence&descAlignY=60&descColor=a78bfa" />

[![Python](https://img.shields.io/badge/Python-3.10+-7c3aed?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Tests](https://img.shields.io/badge/Tests-105%20passing-22c55e?style=flat-square)](tests/)
[![FastAPI](https://img.shields.io/badge/FastAPI-oracle-7c3aed?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Vue 3](https://img.shields.io/badge/Vue%203-dashboard-7c3aed?style=flat-square&logo=vue.js&logoColor=white)](dashboard/)
[![License](https://img.shields.io/badge/License-MIT-7c3aed?style=flat-square)](LICENSE)

**Smart money tracking. Whale signal. Network health.**
Real signal from the network layer — not price noise.

**$ONINE** — `ojZnH8RF2FfehC9FgSyxWm2Y2oatHFpmcSZJZznpump`

</div>

---

## What It Does

Oni Network reads raw Solana on-chain metrics and outputs a **DEMON_LORD → VOID** verdict backed by five weighted flow signals. Built for traders who need network-layer intelligence before price reacts.

```
POST /flow  →  FlowReport { verdict, final_score, metrics, intel }
```

---

## Verdicts

| Verdict | Score | What It Means |
|---------|-------|---------------|
| `DEMON_LORD` | 90–100 | Maximum flow alignment. Smart money is in. |
| `WARLORD` | 75–89 | Strong whale presence, healthy routing. |
| `GUARDIAN` | 60–74 | Stable network, organic adoption signals. |
| `SPIRIT` | 40–59 | Mixed. Watch volume ratios closely. |
| `SHADOW` | 20–39 | Weak flow. Red flags in routing or activity. |
| `VOID` | 0–19 | Dead network or active manipulation. |

---

## Flow Metrics

Five signals, each scored 0–100:

| Signal | Weight | Measures |
|--------|--------|----------|
| **flow_strength** | 25% | Buy/sell ratio, volume velocity, tx count |
| **whale_signal** | 25% | Smart money density, whale wallet count, avg tx size |
| **network_activity** | 20% | Wallet engagement rate, signer diversity |
| **routing_health** | 20% | Failed tx ratio, DEX concentration, dust detection |
| **pulse_score** | 10% | 10-pattern check: buy dominant, SM active, whale present... |

---

## Install

```bash
pip install oni-network
```

Or from source:

```bash
git clone https://github.com/theoninetwork/OniNetwork.git
cd OniNetwork
pip install -e ".[dev]"
```

---

## Usage

### Python

```python
from oni.models import NetworkPulse
from oni.engine import OniEngine

engine = OniEngine()

pulse = NetworkPulse(
    contract_address="YourContractHere",
    total_wallets=5000,
    active_wallets_24h=1200,
    whale_wallets=15,
    smart_money_wallets=60,
    buy_volume_24h=2_500_000,
    sell_volume_24h=800_000,
    tx_count_24h=3500,
    failed_tx_ratio=0.04,
    unique_signers_24h=900,
    avg_tx_size=2200,
    dex_concentration=0.35,
)

report = engine.analyze(pulse)
print(report.verdict)       # WARLORD
print(report.final_score)   # 82.5
print(report.oni_id)        # A3F9B2C1
for line in report.intel:
    print(line)
```

### REST API

```bash
uvicorn oni.server:app --reload
```

```bash
curl -X POST http://localhost:8000/flow \
  -H "Content-Type: application/json" \
  -d '{"contract_address":"YourCA","total_wallets":5000,"active_wallets_24h":1200,"whale_wallets":15,"smart_money_wallets":60,"buy_volume_24h":2500000,"sell_volume_24h":800000,"tx_count_24h":3500,"failed_tx_ratio":0.04,"unique_signers_24h":900,"avg_tx_size":2200,"dex_concentration":0.35}'
```

### Docker

```bash
docker compose up
# API → http://localhost:8000
# Dashboard → http://localhost:3000
```

---

## Architecture

```
NetworkPulse (12 on-chain fields)
       │
       ├─ FlowAgent          → flow_strength   (buy/sell ratio, volume)
       ├─ WhaleAgent         → whale_signal    (smart money, whale density)
       ├─ ActivityAnalyzer   → network_activity (engagement, signers)
       ├─ RoutingAnalyzer    → routing_health  (failed tx, DEX spread)
       └─ PulseAnalyzer      → pulse_score     (10-pattern check)
              │
         OniEngine (weighted average)
              │
         FlowReport { oni_id, verdict, final_score, metrics, intel }
```

---

## Tests

```bash
pytest tests/ -v           # 105 tests
pytest tests/ --cov=oni    # with coverage
```

---

## Intelligence Output

Every report includes `intel` — human-readable signal lines:

```
[ONI-ID: A3F9B2C1]
[FLOW] Buy dominant — 75.8% of volume is accumulation
[WHALE] 15 whale wallets detected | Smart money: 1.2% of active wallets
[PULSE] Active patterns: buy_dominant, sm_active, whale_present
[VERDICT] WARLORD — 82.5
```

---

<div align="center">
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:6b21a8,100:1a0a2e&height=80&section=footer" />
</div>
