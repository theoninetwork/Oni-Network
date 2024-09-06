from __future__ import annotations
from ..models import NetworkPulse


class ActivityAnalyzer:
    """Network activity health — wallet engagement velocity and signer diversity."""

    def score(self, p: NetworkPulse) -> float:
        s = 40.0

        # engagement ratio: active / total wallets
        if p.total_wallets > 0:
            engagement = p.active_wallets_24h / p.total_wallets
            if engagement >= 0.30:
                s += 25   # highly engaged community
            elif engagement >= 0.15:
                s += 15
            elif engagement >= 0.05:
                s += 5
            elif engagement < 0.01:
                s -= 25   # ghost holders, nobody actually using it

        # unique signers diversity — only meaningful when active wallet count is substantial
        if p.active_wallets_24h >= 10:
            signer_ratio = p.unique_signers_24h / p.active_wallets_24h
            if signer_ratio >= 0.80:
                s += 15   # broad participation
            elif signer_ratio >= 0.50:
                s += 7
            elif signer_ratio < 0.20:
                s -= 10   # few wallets generating most activity (bots)

        # absolute wallet count
        if p.total_wallets >= 5000:
            s += 15
        elif p.total_wallets >= 1000:
            s += 5
        elif p.total_wallets < 100:
            s -= 15

        return max(0.0, min(100.0, s))
