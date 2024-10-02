import pytest
from oni.models import NetworkPulse
from oni.agents.flow_agent import FlowAgent
from oni.agents.whale_agent import WhaleAgent


def pulse(**kw) -> NetworkPulse:
    d = dict(
        contract_address="AgentCA01",
        total_wallets=2500, active_wallets_24h=400,
        whale_wallets=5, smart_money_wallets=15,
        buy_volume_24h=500_000, sell_volume_24h=180_000,
        tx_count_24h=700, failed_tx_ratio=0.07,
        unique_signers_24h=330, avg_tx_size=1100.0,
        dex_concentration=0.42,
    )
    d.update(kw)
    return NetworkPulse(**d)


class TestFlowAgent:
    def setup_method(self): self.a = FlowAgent()

    def test_returns_float(self):       assert isinstance(self.a.flow_strength(pulse()), float)
    def test_range(self):               assert 0.0 <= self.a.flow_strength(pulse()) <= 100.0
    def test_buy_dominant_boosts(self):
        low  = self.a.flow_strength(pulse(buy_volume_24h=100_000, sell_volume_24h=900_000))
        high = self.a.flow_strength(pulse(buy_volume_24h=900_000, sell_volume_24h=100_000))
        assert high > low

    def test_high_volume_boosts(self):
        low  = self.a.flow_strength(pulse(buy_volume_24h=1_000,   sell_volume_24h=800))
        high = self.a.flow_strength(pulse(buy_volume_24h=2_000_000, sell_volume_24h=500_000))
        assert high > low

    def test_high_tx_count_boosts(self):
        low  = self.a.flow_strength(pulse(tx_count_24h=10))
        high = self.a.flow_strength(pulse(tx_count_24h=2000))
        assert high > low

    def test_zero_volume(self):
        v = self.a.flow_strength(pulse(buy_volume_24h=0, sell_volume_24h=0))
        assert v < 50

    def test_distribution_penalized(self):
        v = self.a.flow_strength(pulse(buy_volume_24h=100_000, sell_volume_24h=900_000))
        assert v < 45

    def test_flow_intel_buy_dominant(self):
        lines = self.a.flow_intel(pulse(buy_volume_24h=900_000, sell_volume_24h=100_000))
        assert any("FLOW" in l for l in lines)

    def test_flow_intel_distribution(self):
        lines = self.a.flow_intel(pulse(buy_volume_24h=100_000, sell_volume_24h=900_000))
        assert any("Distribution" in l or "distribution" in l.lower() for l in lines)

    def test_flow_intel_returns_list(self): assert isinstance(self.a.flow_intel(pulse()), list)

    def test_flow_intel_high_tx(self):
        lines = self.a.flow_intel(pulse(tx_count_24h=1500))
        assert any("FLOW" in l or "tx" in l.lower() for l in lines)


class TestWhaleAgent:
    def setup_method(self): self.a = WhaleAgent(api_key=None)

    def test_returns_float(self):   assert isinstance(self.a.whale_signal(pulse()), float)
    def test_range(self):           assert 0.0 <= self.a.whale_signal(pulse()) <= 100.0

    def test_smart_money_boosts(self):
        low  = self.a.whale_signal(pulse(smart_money_wallets=0, active_wallets_24h=400))
        high = self.a.whale_signal(pulse(smart_money_wallets=80, active_wallets_24h=400))
        assert high > low

    def test_whale_count_boosts(self):
        low  = self.a.whale_signal(pulse(whale_wallets=0))
        high = self.a.whale_signal(pulse(whale_wallets=15))
        assert high > low

    def test_large_tx_boosts(self):
        low  = self.a.whale_signal(pulse(avg_tx_size=5))
        high = self.a.whale_signal(pulse(avg_tx_size=10_000))
        assert high > low

    def test_no_whales_penalized(self):
        v = self.a.whale_signal(pulse(whale_wallets=0, smart_money_wallets=0, avg_tx_size=5))
        assert v < 45

    def test_whale_intel_smart_money(self):
        lines = self.a.whale_intel(pulse(smart_money_wallets=8))
        assert any("smart money" in l.lower() for l in lines)

    def test_whale_intel_no_whales_warn(self):
        lines = self.a.whale_intel(pulse(whale_wallets=0, smart_money_wallets=0))
        assert any("WARN" in l for l in lines)

    def test_whale_intel_returns_list(self): assert isinstance(self.a.whale_intel(pulse()), list)

    def test_whale_intel_large_tx(self):
        lines = self.a.whale_intel(pulse(avg_tx_size=8_000))
        assert any("institutional" in l.lower() or "Avg tx" in l for l in lines)
