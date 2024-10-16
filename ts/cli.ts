#!/usr/bin/env node
import { NetworkPulse, FlowReport } from "./types";

const API_URL = process.env.ONI_API_URL ?? "http://localhost:8000";

async function analyze(pulse: NetworkPulse): Promise<FlowReport> {
  const res = await fetch(`${API_URL}/flow`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(pulse),
  });
  if (!res.ok) throw new Error(`API error: ${res.status}`);
  return res.json() as Promise<FlowReport>;
}

function printReport(r: FlowReport): void {
  const bar = "═".repeat(56);
  console.log(`\n╔${bar}╗`);
  console.log(`║  ONI NETWORK FLOW REPORT${" ".repeat(31)}║`);
  console.log(`╠${bar}╣`);
  console.log(`║  ONI-ID  : ${r.oni_id.padEnd(44)}║`);
  console.log(`║  CONTRACT: ${r.contract_address.slice(0, 44).padEnd(44)}║`);
  console.log(`║  VERDICT : ${r.verdict.padEnd(44)}║`);
  console.log(`║  SCORE   : ${r.final_score.toFixed(1).padEnd(44)}║`);
  console.log(`╠${bar}╣`);
  console.log(`║  METRICS${" ".repeat(47)}║`);
  const m = r.metrics;
  const pad = (label: string, val: number) =>
    `║  ${label.padEnd(20)}: ${val.toFixed(1).padEnd(33)}║`;
  console.log(pad("Flow Strength", m.flow_strength));
  console.log(pad("Whale Signal", m.whale_signal));
  console.log(pad("Network Activity", m.network_activity));
  console.log(pad("Routing Health", m.routing_health));
  console.log(pad("Pulse Score", m.pulse_score));
  console.log(`╠${bar}╣`);
  console.log(`║  INTEL${" ".repeat(49)}║`);
  for (const line of r.intel) {
    const chunks: string[] = [];
    let s = line;
    while (s.length > 44) { chunks.push(s.slice(0, 44)); s = s.slice(44); }
    chunks.push(s);
    for (const c of chunks) console.log(`║    ${c.padEnd(52)}║`);
  }
  console.log(`╚${bar}╝\n`);
}

async function main(): Promise<void> {
  const sample: NetworkPulse = {
    contract_address: process.argv[2] ?? "DEMO_CONTRACT",
    total_wallets: 5000,
    active_wallets_24h: 1200,
    whale_wallets: 15,
    smart_money_wallets: 60,
    buy_volume_24h: 2_500_000,
    sell_volume_24h: 800_000,
    tx_count_24h: 3500,
    failed_tx_ratio: 0.04,
    unique_signers_24h: 900,
    avg_tx_size: 2200,
    dex_concentration: 0.35,
  };

  try {
    console.log("Scanning on-chain flow...");
    const report = await analyze(sample);
    printReport(report);
  } catch (err) {
    console.error("Error:", (err as Error).message);
    process.exit(1);
  }
}

main();
