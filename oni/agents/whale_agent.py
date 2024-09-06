from __future__ import annotations
import os
from ..models import NetworkPulse


class WhaleAgent:
    """Smart money detection — separates informed accumulation from retail noise."""

    def __init__(self, api_key: str | None = None) -> None:
        self._key = api_key or os.getenv("ANTHROPIC_API_KEY", "")

    def whale_signal(self, p: NetworkPulse) -> float:
        if self._key:
            try:
                return self._llm_signal(p)
            except Exception:
                pass
        return self._heuristic_signal(p)

    # ------------------------------------------------------------------
    def _heuristic_signal(self, p: NetworkPulse) -> float:
        s = 40.0

        # smart money ratio vs total active wallets
        if p.active_wallets_24h > 0:
            sm_ratio = p.smart_money_wallets / p.active_wallets_24h
            if sm_ratio >= 0.15:
                s += 30   # heavy smart money presence
            elif sm_ratio >= 0.08:
                s += 18
            elif sm_ratio >= 0.03:
                s += 8
            elif sm_ratio < 0.005:
                s -= 15   # pure retail, no informed money

        # whale wallet count
        if p.whale_wallets >= 10:
            s += 15
        elif p.whale_wallets >= 5:
            s += 8
        elif p.whale_wallets >= 2:
            s += 3
        elif p.whale_wallets == 0:
            s -= 10

        # avg tx size — larger = more institutional
        if p.avg_tx_size >= 5_000:
            s += 15
        elif p.avg_tx_size >= 1_000:
            s += 7
        elif p.avg_tx_size < 50:
            s -= 10   # micro trades only — retail dominated

        return max(0.0, min(100.0, s))

    def whale_intel(self, p: NetworkPulse) -> list[str]:
        lines: list[str] = []
        if p.smart_money_wallets >= 5:
            lines.append(f"[ONI] {p.smart_money_wallets} smart money wallets detected")
        if p.whale_wallets >= 5:
            lines.append(f"[ONI] {p.whale_wallets} whale wallets accumulating")
        if p.avg_tx_size >= 5_000:
            lines.append(f"[ONI] Avg tx size ${p.avg_tx_size:,.0f} — institutional sizing")
        if p.smart_money_wallets == 0 and p.whale_wallets == 0:
            lines.append("[WARN] No smart money or whale activity detected")
        return lines

    def _llm_signal(self, p: NetworkPulse) -> float:
        import anthropic
        client = anthropic.Anthropic(api_key=self._key)
        prompt = (
            f"Solana token smart money analysis.\n"
            f"Smart money wallets: {p.smart_money_wallets}, Whale wallets: {p.whale_wallets}\n"
            f"Active wallets 24h: {p.active_wallets_24h}, Avg tx size: ${p.avg_tx_size:.0f}\n"
            f"Rate smart money conviction 0-100."
        )
        msg = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=8,
            messages=[{"role": "user", "content": prompt}],
        )
        return float("".join(c for c in msg.content[0].text if c.isdigit() or c == ".") or "50")
