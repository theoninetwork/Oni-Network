export type OniVerdict =
  | "DEMON_LORD"
  | "WARLORD"
  | "GUARDIAN"
  | "SPIRIT"
  | "SHADOW"
  | "VOID";

export interface OniMetrics {
  flow_strength: number;
  whale_signal: number;
  network_activity: number;
  routing_health: number;
  pulse_score: number;
}

export interface FlowReport {
  oni_id: string;
  contract_address: string;
  verdict: OniVerdict;
  final_score: number;
  metrics: OniMetrics;
  intel: string[];
  timestamp: number;
}

export interface NetworkPulse {
  contract_address: string;
  total_wallets: number;
  active_wallets_24h: number;
  whale_wallets: number;
  smart_money_wallets: number;
  buy_volume_24h: number;
  sell_volume_24h: number;
  tx_count_24h: number;
  failed_tx_ratio: number;
  unique_signers_24h: number;
  avg_tx_size: number;
  dex_concentration: number;
}
