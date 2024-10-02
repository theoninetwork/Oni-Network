import pytest
from oni.models import NetworkPulse
from oni.analyzers.activity_analyzer import ActivityAnalyzer
from oni.analyzers.routing_analyzer import RoutingAnalyzer
from oni.analyzers.pulse_analyzer import PulseAnalyzer, _PULSE_PATTERNS


def pulse(**kw) -> NetworkPulse:
    d = dict(
        contract_address="AnalyzerCA",
        total_wallets=2000, active_wallets_24h=300,
        whale_wallets=4, smart_money_wallets=12,
        buy_volume_24h=400_000, sell_volume_24h=150_000,
        tx_count_24h=500, failed_tx_ratio=0.07,
        unique_signers_24h=250, avg_tx_size=900.0,
        dex_concentration=0.45,
    )
    d.update(kw)
    return NetworkPulse(**d)


class TestActivityAnalyzer:
    def setup_method(self): self.a = ActivityAnalyzer()

    def test_returns_float(self):    assert isinstance(self.a.score(pulse()), float)
    def test_range(self):            assert 0.0 <= self.a.score(pulse()) <= 100.0

    def test_high_engagement_boosts(self):
        low  = self.a.score(pulse(active_wallets_24h=5,   total_wallets=2000))
        high = self.a.score(pulse(active_wallets_24h=800, total_wallets=2000))
        assert high > low

    def test_ghost_holders_penalized(self):
        v = self.a.score(pulse(active_wallets_24h=2, total_wallets=5000))
        assert v < 35

    def test_broad_signers_boosts(self):
        low  = self.a.score(pulse(unique_signers_24h=20,  active_wallets_24h=300))
        high = self.a.score(pulse(unique_signers_24h=280, active_wallets_24h=300))
        assert high > low

    def test_high_wallet_count_boosts(self):
        low  = self.a.score(pulse(total_wallets=50))
        high = self.a.score(pulse(total_wallets=10000))
        assert high > low

    def test_small_wallet_count_penalized(self):
        v = self.a.score(pulse(total_wallets=30, active_wallets_24h=2))
        assert v < 35

    def test_fully_engaged(self):
        v = self.a.score(pulse(
            total_wallets=5000, active_wallets_24h=2000,
            unique_signers_24h=1800,
        ))
        assert v >= 70


class TestRoutingAnalyzer:
    def setup_method(self): self.a = RoutingAnalyzer()

    def test_returns_float(self):    assert isinstance(self.a.score(pulse()), float)
    def test_range(self):            assert 0.0 <= self.a.score(pulse()) <= 100.0

    def test_low_failure_boosts(self):
        low  = self.a.score(pulse(failed_tx_ratio=0.60))
        high = self.a.score(pulse(failed_tx_ratio=0.02))
        assert high > low

    def test_diverse_dex_boosts(self):
        concentrated = self.a.score(pulse(dex_concentration=0.95))
        diverse      = self.a.score(pulse(dex_concentration=0.30))
        assert diverse > concentrated

    def test_healthy_tx_size_boosts(self):
        dust  = self.a.score(pulse(avg_tx_size=3))
        good  = self.a.score(pulse(avg_tx_size=500))
        assert good > dust

    def test_high_failure_penalized(self):
        v = self.a.score(pulse(failed_tx_ratio=0.70))
        assert v < 35

    def test_routing_flags_failure(self):
        flags = self.a.routing_flags(pulse(failed_tx_ratio=0.50))
        assert any("Failed" in f or "failed" in f.lower() for f in flags)

    def test_routing_flags_dex_conc(self):
        flags = self.a.routing_flags(pulse(dex_concentration=0.92))
        assert any("DEX" in f for f in flags)

    def test_routing_flags_dust(self):
        flags = self.a.routing_flags(pulse(avg_tx_size=5))
        assert any("dust" in f.lower() or "$10" in f for f in flags)

    def test_routing_flags_clean_empty(self):
        flags = self.a.routing_flags(pulse(failed_tx_ratio=0.03, dex_concentration=0.40, avg_tx_size=500))
        assert len(flags) == 0


class TestPulseAnalyzer:
    def setup_method(self): self.a = PulseAnalyzer()

    def test_returns_float(self):       assert isinstance(self.a.score(pulse()), float)
    def test_range(self):               assert 0.0 <= self.a.score(pulse()) <= 100.0

    def test_all_patterns_pass(self):
        v = self.a.score(pulse(
            buy_volume_24h=800_000, sell_volume_24h=200_000,
            smart_money_wallets=5, whale_wallets=3,
            failed_tx_ratio=0.05, dex_concentration=0.50,
            avg_tx_size=200, active_wallets_24h=150,
            tx_count_24h=300, unique_signers_24h=120,
            total_wallets=1500,
        ))
        assert v >= 90

    def test_all_patterns_fail(self):
        v = self.a.score(pulse(
            buy_volume_24h=100, sell_volume_24h=900,
            smart_money_wallets=0, whale_wallets=0,
            failed_tx_ratio=0.60, dex_concentration=0.95,
            avg_tx_size=3, active_wallets_24h=2,
            tx_count_24h=10, unique_signers_24h=1,
            total_wallets=1000,
        ))
        assert v <= 10

    def test_active_patterns_returns_list(self):    assert isinstance(self.a.active_patterns(pulse()), list)
    def test_buy_dominant_pattern(self):
        p = self.a.active_patterns(pulse(buy_volume_24h=900_000, sell_volume_24h=100_000))
        assert "buy_dominant" in p

    def test_sell_dominant_no_pattern(self):
        p = self.a.active_patterns(pulse(buy_volume_24h=100_000, sell_volume_24h=900_000))
        assert "buy_dominant" not in p

    def test_10_patterns_defined(self):    assert len(_PULSE_PATTERNS) == 10
    def test_score_per_pattern(self):
        none = self.a.score(pulse(buy_volume_24h=100, sell_volume_24h=900,
                                  smart_money_wallets=0, whale_wallets=0,
                                  failed_tx_ratio=0.80, dex_concentration=0.99,
                                  avg_tx_size=2, active_wallets_24h=1,
                                  tx_count_24h=5, unique_signers_24h=0,
                                  total_wallets=1000))
        one = self.a.score(pulse(buy_volume_24h=900_000, sell_volume_24h=100_000,
                                 smart_money_wallets=0, whale_wallets=0,
                                 failed_tx_ratio=0.80, dex_concentration=0.99,
                                 avg_tx_size=2, active_wallets_24h=1,
                                 tx_count_24h=5, unique_signers_24h=0,
                                 total_wallets=1000))
        assert one > none
