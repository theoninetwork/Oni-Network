<template>
  <div class="app">
    <header class="app-header">
      <h1>ONI NETWORK</h1>
      <p class="tagline">On-Chain Flow Intelligence — Smart Money & Whale Signal</p>
    </header>

    <main class="main">
      <form class="scan-form" @submit.prevent="scan">
        <input
          v-model="contractAddress"
          class="ca-input"
          placeholder="Enter contract address..."
          required
        />
        <button type="submit" class="scan-btn" :disabled="loading">
          {{ loading ? "SCANNING..." : "SCAN FLOW" }}
        </button>
      </form>

      <div v-if="error" class="error-box">{{ error }}</div>

      <div v-if="reports.length" class="reports-grid">
        <FlowCard v-for="r in reports" :key="r.oni_id" :report="r" />
      </div>

      <div v-if="!reports.length && !loading" class="empty-state">
        Enter a contract address to scan on-chain flow patterns.
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref } from "vue";
import FlowCard from "./FlowCard.vue";
import type { FlowReport, NetworkPulse } from "./types";

const API_URL = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

const contractAddress = ref("");
const reports = ref<FlowReport[]>([]);
const loading = ref(false);
const error = ref("");

async function scan(): Promise<void> {
  loading.value = true;
  error.value = "";
  const pulse: NetworkPulse = {
    contract_address: contractAddress.value,
    total_wallets: 4000,
    active_wallets_24h: 800,
    whale_wallets: 10,
    smart_money_wallets: 40,
    buy_volume_24h: 1_500_000,
    sell_volume_24h: 600_000,
    tx_count_24h: 2000,
    failed_tx_ratio: 0.05,
    unique_signers_24h: 600,
    avg_tx_size: 1800,
    dex_concentration: 0.38,
  };
  try {
    const res = await fetch(`${API_URL}/flow`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(pulse),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const report: FlowReport = await res.json();
    reports.value = [report, ...reports.value.slice(0, 11)];
  } catch (e) {
    error.value = (e as Error).message;
  } finally {
    loading.value = false;
  }
}
</script>

<style>
* { box-sizing: border-box; margin: 0; padding: 0; }
body { background: #050508; color: #cdd6f4; font-family: "JetBrains Mono", monospace; min-height: 100vh; }
</style>

<style scoped>
.app { max-width: 1200px; margin: 0 auto; padding: 24px 16px; }
.app-header { text-align: center; margin-bottom: 32px; }
.app-header h1 { font-size: 2.4rem; font-weight: 700; letter-spacing: 4px; color: #f38ba8; }
.tagline { font-size: 0.75rem; color: #6c7086; margin-top: 6px; }
.scan-form { display: flex; gap: 12px; margin-bottom: 24px; }
.ca-input { flex: 1; padding: 10px 14px; background: #0d0d0d; border: 1px solid #1e1e2e; border-radius: 6px; color: #cdd6f4; font-size: 0.85rem; font-family: inherit; }
.ca-input:focus { outline: none; border-color: #f38ba8; }
.scan-btn { padding: 10px 24px; background: #f38ba8; border: none; border-radius: 6px; color: #1e1e2e; font-weight: 700; font-family: inherit; cursor: pointer; letter-spacing: 1px; }
.scan-btn:disabled { opacity: 0.5; cursor: not-allowed; }
.error-box { background: #1e1e2e; border: 1px solid #f38ba8; color: #f38ba8; padding: 10px 14px; border-radius: 6px; margin-bottom: 16px; font-size: 0.8rem; }
.reports-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(360px, 1fr)); gap: 16px; }
.empty-state { text-align: center; color: #45475a; font-size: 0.8rem; padding: 60px 0; }
</style>
