from __future__ import annotations
import hashlib
import time
from .models import NetworkPulse, OniMetrics, FlowReport, OniVerdict
from .agents.flow_agent import FlowAgent
from .agents.whale_agent import WhaleAgent
from .analyzers.activity_analyzer import ActivityAnalyzer
from .analyzers.routing_analyzer import RoutingAnalyzer
from .analyzers.pulse_analyzer import PulseAnalyzer


class OniEngine:
    """The Oni intelligence engine — reads network flow and issues a verdict."""

    def __init__(self, api_key: str | None = None) -> None:
        self._flow     = FlowAgent()
        self._whale    = WhaleAgent(api_key)
        self._activity = ActivityAnalyzer()
        self._routing  = RoutingAnalyzer()
        self._pulse    = PulseAnalyzer()

    # ------------------------------------------------------------------
    def analyze(self, pulse: NetworkPulse) -> FlowReport:
        metrics = OniMetrics(
            flow_strength    = self._flow.flow_strength(pulse),
            whale_signal     = self._whale.whale_signal(pulse),
            network_activity = self._activity.score(pulse),
            routing_health   = self._routing.score(pulse),
            pulse_score      = self._pulse.score(pulse),
        )
        score   = metrics.final_score()
        verdict = self._verdict(score)
        intel   = self._build_intel(pulse, metrics, verdict)

        return FlowReport(
            oni_id           = self._oni_id(pulse.contract_address),
            contract_address = pulse.contract_address,
            verdict          = verdict,
            metrics          = metrics,
            final_score      = round(score, 2),
            intel            = intel,
            timestamp        = time.time(),
        )

    # ------------------------------------------------------------------
    @staticmethod
    def _verdict(score: float) -> OniVerdict:
        if score >= 90: return OniVerdict.DEMON_LORD
        if score >= 75: return OniVerdict.WARLORD
        if score >= 60: return OniVerdict.GUARDIAN
        if score >= 40: return OniVerdict.SPIRIT
        if score >= 20: return OniVerdict.SHADOW
        return OniVerdict.VOID

    @staticmethod
    def _oni_id(address: str) -> str:
        return hashlib.sha256(address.encode()).hexdigest()[:8].upper()

    def _build_intel(
        self,
        pulse: NetworkPulse,
        metrics: OniMetrics,
        verdict: OniVerdict,
    ) -> list[str]:
        lines: list[str] = []
        lines.append(f"[ONI] Network scan — {self._oni_id(pulse.contract_address)}")

        for line in self._flow.flow_intel(pulse):
            lines.append(line)
        for line in self._whale.whale_intel(pulse):
            lines.append(line)
        for flag in self._routing.routing_flags(pulse):
            lines.append(flag)

        patterns = self._pulse.active_patterns(pulse)
        if patterns:
            lines.append(f"[PULSE] Active: {', '.join(patterns[:4])}")

        if metrics.network_activity >= 70:
            lines.append("[NET] Strong wallet engagement detected")
        elif metrics.network_activity < 30:
            lines.append("[NET] Low engagement — ghost holders dominating")

        lines.append(f"[VERDICT] {verdict.value} — {metrics.final_score():.1f}/100")
        return lines
