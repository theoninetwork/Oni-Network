from __future__ import annotations
from ..models import NetworkPulse


class RoutingAnalyzer:
    """Routing health — DEX diversity, failed tx ratio, transaction size distribution."""

    def score(self, p: NetworkPulse) -> float:
        s = 50.0

        # failed tx ratio — high failure = bots/spam or congestion manipulation
        if p.failed_tx_ratio <= 0.05:
            s += 20   # clean execution
        elif p.failed_tx_ratio <= 0.15:
            s += 8
        elif p.failed_tx_ratio <= 0.30:
            s -= 5
        elif p.failed_tx_ratio > 0.50:
            s -= 35   # more than half txs failing — something is wrong

        # DEX concentration — diversified routing = healthier
        if p.dex_concentration <= 0.40:
            s += 20   # volume spread across multiple DEXes
        elif p.dex_concentration <= 0.65:
            s += 8
        elif p.dex_concentration >= 0.90:
            s -= 15   # 90%+ on single DEX — vulnerable and bot-heavy

        # avg tx size quality
        if 200 <= p.avg_tx_size <= 20_000:
            s += 10   # organic range
        elif p.avg_tx_size < 10:
            s -= 15   # dust transactions — bot spam
        elif p.avg_tx_size > 100_000:
            s -= 5    # very large only — thin participation

        return max(0.0, min(100.0, s))

    def routing_flags(self, p: NetworkPulse) -> list[str]:
        flags: list[str] = []
        if p.failed_tx_ratio > 0.30:
            flags.append(f"[WARN] Failed tx ratio {p.failed_tx_ratio:.0%} — bot activity or manipulation")
        if p.dex_concentration >= 0.85:
            flags.append("[WARN] DEX concentration >85% — single point of failure")
        if p.avg_tx_size < 10:
            flags.append("[WARN] Avg tx size <$10 — dust spam detected")
        return flags
