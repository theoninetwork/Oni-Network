from __future__ import annotations
from ..models import NetworkPulse

# Blessed pattern checks against NetworkPulse
_PULSE_PATTERNS: dict[str, object] = {
    "buy_dominant":        lambda p: p.buy_volume_24h > p.sell_volume_24h,
    "smart_money_present": lambda p: p.smart_money_wallets >= 3,
    "whale_present":       lambda p: p.whale_wallets >= 2,
    "low_failure_rate":    lambda p: p.failed_tx_ratio <= 0.10,
    "high_engagement":     lambda p: p.total_wallets > 0 and p.active_wallets_24h / p.total_wallets >= 0.10,
    "diverse_dex":         lambda p: p.dex_concentration <= 0.60,
    "healthy_tx_size":     lambda p: p.avg_tx_size >= 100,
    "active_community":    lambda p: p.active_wallets_24h >= 100,
    "high_tx_volume":      lambda p: p.tx_count_24h >= 200,
    "broad_signers":       lambda p: p.active_wallets_24h > 0 and p.unique_signers_24h / p.active_wallets_24h >= 0.50,
}

_SCORE_PER_PATTERN = 100.0 / len(_PULSE_PATTERNS)


class PulseAnalyzer:
    """Pulse score — composite anomaly detection and blessed network pattern matching."""

    def score(self, p: NetworkPulse) -> float:
        passed = sum(1 for check in _PULSE_PATTERNS.values() if check(p))  # type: ignore[operator]
        return round(passed * _SCORE_PER_PATTERN, 2)

    def active_patterns(self, p: NetworkPulse) -> list[str]:
        return [name for name, check in _PULSE_PATTERNS.items() if check(p)]  # type: ignore[operator]
