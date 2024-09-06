from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum


class OniVerdict(str, Enum):
    DEMON_LORD = "DEMON_LORD"   # 90-100 — elite smart money, full accumulation
    WARLORD    = "WARLORD"      # 75-89  — strong flow signals, whales loading
    GUARDIAN   = "GUARDIAN"     # 60-74  — healthy activity, watch closely
    SPIRIT     = "SPIRIT"       # 40-59  — mixed flow, inconclusive
    SHADOW     = "SHADOW"       # 20-39  — distribution dominant, fading
    VOID       = "VOID"         # 0-19   — network dead or abandoned


@dataclass
class NetworkPulse:
    contract_address:    str
    total_wallets:       int
    active_wallets_24h:  int     # wallets that transacted in last 24h
    whale_wallets:       int     # wallets holding >1% supply
    smart_money_wallets: int     # wallets previously holding winning tokens
    buy_volume_24h:      float   # USD
    sell_volume_24h:     float   # USD
    tx_count_24h:        int
    failed_tx_ratio:     float   # 0.0–1.0
    unique_signers_24h:  int
    avg_tx_size:         float   # USD
    dex_concentration:   float   # 0.0–1.0 (1.0 = all volume on single DEX)


@dataclass
class OniMetrics:
    flow_strength:    float   # buy/sell flow direction
    whale_signal:     float   # smart money vs retail ratio
    network_activity: float   # wallet engagement and velocity
    routing_health:   float   # DEX diversity, failed tx, tx size quality
    pulse_score:      float   # anomaly and pattern composite

    def final_score(self) -> float:
        return (
            self.flow_strength    * 0.25 +
            self.whale_signal     * 0.25 +
            self.network_activity * 0.20 +
            self.routing_health   * 0.20 +
            self.pulse_score      * 0.10
        )


@dataclass
class FlowReport:
    oni_id:           str
    contract_address: str
    verdict:          OniVerdict
    metrics:          OniMetrics
    final_score:      float
    intel:            list[str] = field(default_factory=list)
    timestamp:        float = 0.0
