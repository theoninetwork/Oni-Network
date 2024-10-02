import pytest
from oni.models import NetworkPulse, OniMetrics, FlowReport, OniVerdict


def pulse(**kw) -> NetworkPulse:
    d = dict(
        contract_address="OniTestCA01",
        total_wallets=3000, active_wallets_24h=450,
        whale_wallets=6, smart_money_wallets=18,
        buy_volume_24h=600_000, sell_volume_24h=200_000,
        tx_count_24h=800, failed_tx_ratio=0.06,
        unique_signers_24h=380, avg_tx_size=1200.0,
        dex_concentration=0.45,
    )
    d.update(kw)
    return NetworkPulse(**d)


def metrics(**kw) -> OniMetrics:
    d = dict(flow_strength=70, whale_signal=65, network_activity=60,
             routing_health=70, pulse_score=60)
    d.update(kw)
    return OniMetrics(**d)


# NetworkPulse
def test_pulse_creation():
    p = pulse()
    assert p.contract_address == "OniTestCA01"
    assert p.total_wallets == 3000

def test_pulse_buy_stored():     assert pulse(buy_volume_24h=500_000).buy_volume_24h == 500_000
def test_pulse_sell_stored():    assert pulse(sell_volume_24h=100_000).sell_volume_24h == 100_000
def test_pulse_zero_volume():    p = pulse(buy_volume_24h=0, sell_volume_24h=0); assert p.buy_volume_24h == 0
def test_pulse_failed_ratio():   assert pulse(failed_tx_ratio=0.20).failed_tx_ratio == 0.20
def test_pulse_dex_conc():       assert pulse(dex_concentration=0.80).dex_concentration == 0.80

# OniMetrics
def test_metrics_full():
    m = OniMetrics(flow_strength=100, whale_signal=100, network_activity=100,
                   routing_health=100, pulse_score=100)
    assert m.final_score() == pytest.approx(100.0)

def test_metrics_zero():
    m = OniMetrics(flow_strength=0, whale_signal=0, network_activity=0,
                   routing_health=0, pulse_score=0)
    assert m.final_score() == pytest.approx(0.0)

def test_metrics_weights_sum():
    assert 0.25 + 0.25 + 0.20 + 0.20 + 0.10 == pytest.approx(1.0)

def test_metrics_partial():
    m = OniMetrics(flow_strength=80, whale_signal=70, network_activity=60,
                   routing_health=75, pulse_score=50)
    expected = 80*0.25 + 70*0.25 + 60*0.20 + 75*0.20 + 50*0.10
    assert m.final_score() == pytest.approx(expected)

# OniVerdict
def test_verdict_six_levels():  assert len(OniVerdict) == 6
def test_verdict_demon_lord():  assert OniVerdict.DEMON_LORD == "DEMON_LORD"
def test_verdict_warlord():     assert OniVerdict.WARLORD    == "WARLORD"
def test_verdict_guardian():    assert OniVerdict.GUARDIAN   == "GUARDIAN"
def test_verdict_spirit():      assert OniVerdict.SPIRIT     == "SPIRIT"
def test_verdict_shadow():      assert OniVerdict.SHADOW     == "SHADOW"
def test_verdict_void():        assert OniVerdict.VOID       == "VOID"

# FlowReport
def test_report_creation():
    r = FlowReport(oni_id="AA11BB22", contract_address="X",
                   verdict=OniVerdict.WARLORD, metrics=metrics(), final_score=78.5)
    assert r.verdict == OniVerdict.WARLORD
    assert r.final_score == 78.5

def test_report_intel_default():
    r = FlowReport(oni_id="X", contract_address="Y",
                   verdict=OniVerdict.VOID, metrics=metrics(), final_score=10)
    assert r.intel == []

def test_report_with_intel():
    r = FlowReport(oni_id="X", contract_address="Y",
                   verdict=OniVerdict.SPIRIT, metrics=metrics(), final_score=45,
                   intel=["[ONI] 5 smart money wallets detected"])
    assert len(r.intel) == 1
