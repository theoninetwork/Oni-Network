from __future__ import annotations
from ..models import NetworkPulse


class FlowAgent:
    """Measures net flow direction — accumulation vs distribution disguised as buying."""

    def flow_strength(self, p: NetworkPulse) -> float:
        s = 40.0

        total_vol = p.buy_volume_24h + p.sell_volume_24h
        if total_vol > 0:
            flow_ratio = p.buy_volume_24h / total_vol
            if flow_ratio >= 0.70:
                s += 30   # strong accumulation
            elif flow_ratio >= 0.58:
                s += 18
            elif flow_ratio >= 0.50:
                s += 6
            elif flow_ratio >= 0.40:
                s -= 10
            else:
                s -= 25   # distribution dominant

        # absolute buy volume health
        if p.buy_volume_24h >= 1_000_000:
            s += 20
        elif p.buy_volume_24h >= 250_000:
            s += 10
        elif p.buy_volume_24h >= 50_000:
            s += 3
        elif p.buy_volume_24h < 5_000:
            s -= 15

        # tx count signal
        if p.tx_count_24h >= 1000:
            s += 10
        elif p.tx_count_24h < 50:
            s -= 10

        return max(0.0, min(100.0, s))

    def flow_intel(self, p: NetworkPulse) -> list[str]:
        lines: list[str] = []
        total = p.buy_volume_24h + p.sell_volume_24h
        if total > 0:
            ratio = p.buy_volume_24h / total
            if ratio >= 0.65:
                lines.append(f"[FLOW] Buy pressure dominant — {ratio:.0%} of volume")
            elif ratio < 0.40:
                lines.append(f"[FLOW] Distribution signal — only {ratio:.0%} buy side")
        if p.tx_count_24h >= 1000:
            lines.append(f"[FLOW] High transaction density — {p.tx_count_24h} txs/24h")
        return lines
