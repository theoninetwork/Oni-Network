<template>
  <div class="flow-card" :class="verdictClass">
    <div class="card-header">
      <span class="oni-id">{{ report.oni_id }}</span>
      <span class="verdict-badge">{{ report.verdict.replace("_", " ") }}</span>
    </div>
    <div class="contract">{{ report.contract_address }}</div>
    <div class="score-row">
      <span class="score-label">FLOW SCORE</span>
      <span class="score-value">{{ report.final_score.toFixed(1) }}</span>
    </div>
    <div class="metrics-grid">
      <div v-for="(val, key) in report.metrics" :key="key" class="metric-item">
        <span class="metric-label">{{ formatKey(key) }}</span>
        <div class="metric-bar">
          <div class="metric-fill" :style="{ width: val + '%' }" />
        </div>
        <span class="metric-val">{{ val.toFixed(0) }}</span>
      </div>
    </div>
    <ul class="intel-list">
      <li v-for="(line, i) in report.intel" :key="i">{{ line }}</li>
    </ul>
  </div>
</template>

<script setup lang="ts">
import { computed } from "vue";
import type { FlowReport } from "./types";

const props = defineProps<{ report: FlowReport }>();

const verdictClass = computed(() => ({
  "verdict-demon": props.report.verdict === "DEMON_LORD",
  "verdict-warlord": props.report.verdict === "WARLORD",
  "verdict-guardian": props.report.verdict === "GUARDIAN",
  "verdict-spirit": props.report.verdict === "SPIRIT",
  "verdict-shadow": props.report.verdict === "SHADOW",
  "verdict-void": props.report.verdict === "VOID",
}));

function formatKey(k: string): string {
  return k.replace(/_/g, " ").replace(/\b\w/g, (c) => c.toUpperCase());
}
</script>

<style scoped>
.flow-card {
  background: #0d0d0d;
  border: 1px solid #1e1e2e;
  border-radius: 8px;
  padding: 20px;
  font-family: "JetBrains Mono", monospace;
  color: #cdd6f4;
}
.card-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }
.oni-id { font-size: 1.1rem; font-weight: 700; letter-spacing: 2px; }
.verdict-badge { padding: 2px 10px; border-radius: 4px; font-size: 0.75rem; font-weight: 600; }
.contract { font-size: 0.7rem; color: #6c7086; margin-bottom: 12px; word-break: break-all; }
.score-row { display: flex; justify-content: space-between; margin-bottom: 14px; }
.score-label { font-size: 0.7rem; color: #6c7086; align-self: center; }
.score-value { font-size: 2rem; font-weight: 700; }
.metrics-grid { display: flex; flex-direction: column; gap: 6px; margin-bottom: 14px; }
.metric-item { display: grid; grid-template-columns: 130px 1fr 36px; align-items: center; gap: 8px; }
.metric-label { font-size: 0.65rem; color: #a6adc8; }
.metric-bar { height: 4px; background: #1e1e2e; border-radius: 2px; overflow: hidden; }
.metric-fill { height: 100%; background: currentColor; border-radius: 2px; transition: width 0.4s; }
.metric-val { font-size: 0.7rem; text-align: right; }
.intel-list { list-style: none; padding: 0; margin: 0; font-size: 0.65rem; color: #a6adc8; }
.intel-list li { padding: 2px 0; border-top: 1px solid #1e1e2e; }
.verdict-demon  { border-color: #f38ba8; color: #f38ba8; }
.verdict-warlord { border-color: #fab387; color: #fab387; }
.verdict-guardian { border-color: #a6e3a1; color: #a6e3a1; }
.verdict-spirit  { border-color: #89b4fa; color: #89b4fa; }
.verdict-shadow  { border-color: #6c7086; color: #6c7086; }
.verdict-void    { border-color: #313244; color: #45475a; }
</style>
