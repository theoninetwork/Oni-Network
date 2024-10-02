import pytest
from oni.models import NetworkPulse, OniVerdict
from oni.engine import OniEngine


def pulse(**kw) -> NetworkPulse:
    d = dict(
        contract_address="EngineCA01",
        total_wallets=3000, active_wallets_24h=500,
        whale_wallets=8, smart_money_wallets=20,
        buy_volume_24h=700_000, sell_volume_24h=200_000,
        tx_count_24h=900, failed_tx_ratio=0.05,
        unique_signers_24h=420, avg_tx_size=1400.0,
        dex_concentration=0.40,
    )
    d.update(kw)
    return NetworkPulse(**d)


@pytest.fixture
def engine():
    return OniEngine(api_key=None)


def test_analyze_returns_report(engine):        assert engine.analyze(pulse()) is not None
def test_report_verdict_type(engine):           assert isinstance(engine.analyze(pulse()).verdict, OniVerdict)
def test_report_oni_id_8chars(engine):          assert len(engine.analyze(pulse()).oni_id) == 8
def test_report_oni_id_uppercase(engine):       r = engine.analyze(pulse()); assert r.oni_id == r.oni_id.upper()
def test_report_score_range(engine):            r = engine.analyze(pulse()); assert 0.0 <= r.final_score <= 100.0
def test_report_intel_not_empty(engine):        assert len(engine.analyze(pulse()).intel) > 0
def test_report_intel_has_verdict(engine):      assert any("VERDICT" in l for l in engine.analyze(pulse()).intel)
def test_report_contract_preserved(engine):
    r = engine.analyze(pulse(contract_address="UNIQUEONI"))
    assert r.contract_address == "UNIQUEONI"

def test_report_timestamp_set(engine):
    import time
    r = engine.analyze(pulse())
    assert r.timestamp >= time.time() - 2

def test_void_for_dead_network(engine):
    r = engine.analyze(pulse(
        total_wallets=10, active_wallets_24h=1,
        whale_wallets=0, smart_money_wallets=0,
        buy_volume_24h=50, sell_volume_24h=5000,
        tx_count_24h=5, failed_tx_ratio=0.80,
        unique_signers_24h=1, avg_tx_size=3,
        dex_concentration=0.99,
    ))
    assert r.verdict in (OniVerdict.VOID, OniVerdict.SHADOW)

def test_high_verdict_for_blessed(engine):
    r = engine.analyze(pulse(
        total_wallets=10000, active_wallets_24h=3500,
        whale_wallets=20, smart_money_wallets=80,
        buy_volume_24h=5_000_000, sell_volume_24h=500_000,
        tx_count_24h=5000, failed_tx_ratio=0.02,
        unique_signers_24h=3000, avg_tx_size=8000,
        dex_concentration=0.30,
    ))
    assert r.verdict in (OniVerdict.DEMON_LORD, OniVerdict.WARLORD, OniVerdict.GUARDIAN)

def test_different_contracts_different_ids(engine):
    r1 = engine.analyze(pulse(contract_address="AAA"))
    r2 = engine.analyze(pulse(contract_address="BBB"))
    assert r1.oni_id != r2.oni_id

def test_metrics_all_in_range(engine):
    m = engine.analyze(pulse()).metrics
    for v in [m.flow_strength, m.whale_signal, m.network_activity, m.routing_health, m.pulse_score]:
        assert 0.0 <= v <= 100.0

def test_routing_warn_in_intel(engine):
    r = engine.analyze(pulse(failed_tx_ratio=0.60, dex_concentration=0.95))
    assert any("WARN" in l for l in r.intel)

def test_flow_intel_in_report(engine):
    r = engine.analyze(pulse(buy_volume_24h=2_000_000, sell_volume_24h=100_000))
    assert any("FLOW" in l for l in r.intel)
