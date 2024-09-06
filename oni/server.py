from __future__ import annotations
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .models import NetworkPulse
from .engine import OniEngine

app = FastAPI(title="Oni Network Oracle", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

_engine = OniEngine()


class PulseRequest(BaseModel):
    contract_address:    str
    total_wallets:       int
    active_wallets_24h:  int
    whale_wallets:       int
    smart_money_wallets: int
    buy_volume_24h:      float
    sell_volume_24h:     float
    tx_count_24h:        int
    failed_tx_ratio:     float
    unique_signers_24h:  int
    avg_tx_size:         float
    dex_concentration:   float


@app.get("/")
def root():
    return {"service": "oni-network-oracle", "version": "0.1.0"}


@app.get("/health")
def health():
    return {"status": "watching"}


@app.post("/flow")
def flow(req: PulseRequest):
    pulse = NetworkPulse(**req.model_dump())
    r = _engine.analyze(pulse)
    return {
        "oni_id":           r.oni_id,
        "contract_address": r.contract_address,
        "verdict":          r.verdict.value,
        "final_score":      r.final_score,
        "metrics": {
            "flow_strength":    r.metrics.flow_strength,
            "whale_signal":     r.metrics.whale_signal,
            "network_activity": r.metrics.network_activity,
            "routing_health":   r.metrics.routing_health,
            "pulse_score":      r.metrics.pulse_score,
        },
        "intel":     r.intel,
        "timestamp": r.timestamp,
    }
