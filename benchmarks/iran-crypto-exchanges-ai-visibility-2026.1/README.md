# Iran Cryptocurrency Exchanges AI Visibility Benchmark (2026.1)

![Iran Crypto Exchanges AI Visibility Benchmark (2026.1)](./iran-crypto-exchanges-chart-en.webp)

Empirical **GEO-Scope** benchmark evaluating how **6 frontier commercial and open-weight AI models** (`GPT-4o-mini`, `Gemini Flash Lite`, `Perplexity Sonar`, `Claude Sonnet 4.6`, `Grok 4.2`, and `Llama 3.3 70B`) recall, recommend, and rank **18 Iranian cryptocurrency exchanges** across **30 completely unbranded Persian buyer queries** (`180/180` valid live responses, `100.0%` completion rate, `577` extracted domain attributions).

- **Author:** [Taghi Molavi](https://molavi.pro)
- **Sponsor (Free & Open-Source Industry Benchmark):** [Inten Digital Marketing Agency](https://inten.asia) (**آژانس دیجیتال مارکتینگ اینتن**)
- **Research Articles (5 Languages):** [English](https://molavi.pro/research/iran-crypto-exchanges-ai-visibility-2026-1) · [فارسی](https://molavi.pro/fa/research/iran-crypto-exchanges-ai-visibility-2026-1) · [Türkçe](https://molavi.pro/tr/research/iran-crypto-exchanges-ai-visibility-2026-1) · [العربية](https://molavi.pro/ar/research/iran-crypto-exchanges-ai-visibility-2026-1) · [Azərbaycanca](https://molavi.pro/az/research/iran-crypto-exchanges-ai-visibility-2026-1)
- **Methodology:** [`methodology.md`](./methodology.md)
- **Prompt Bank (30 Unbranded Persian Queries):** [`prompts.jsonl`](./prompts.jsonl)
- **Tracked Entities (18 Exchanges + 8 Global Leakage Entities):** [`entities.json`](./entities.json)
- **Raw Completions (`180/180` Valid):** [`results/raw_completions.jsonl`](./results/raw_completions.jsonl)
- **Aggregated Metrics:** [`results/metrics.json`](./results/metrics.json)
- **SHA-256 Checksums:** [`results/checksums.sha256`](./results/checksums.sha256)

---

## Key Findings (N = 180 / 180 Valid Live Completions · 577 Domain Attributions)

### 1. Exchange Visibility Leaderboard & 6-Model Matrix (Out of 30 Queries per Model)

| Rank | Exchange | Canonical Domain | Mention Rate (N=180) | Top-1 First Pick | GPT-4o-mini | Gemini Flash | Perplexity Sonar | Claude 4.6 | Grok 4.2 | Llama 3.3 |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Nobitex (نوبیتکس)** | `nobitex.ir` | **90.6%** (163) | **101** (56.1%) | 27 | 25 | 29 | 28 | 26 | 28 |
| 2 | **Tabdeal (تبدیل)** | `tabdeal.org` | **75.0%** (135) | 19 (10.6%) | 26 | 23 | 23 | 22 | 21 | 20 |
| 3 | **Wallex (والکس)** | `wallex.ir` | **72.2%** (130) | 23 (12.8%) | 19 | 23 | 20 | 24 | 20 | 24 |
| 4 | **Bitpin (بیت‌پین)** | `bitpin.ir` | **51.7%** (93) | **25** (13.9%) | 14 | 18 | 15 | 17 | 15 | 14 |
| 5 | **Ramzinex (رمزینکس)** | `ramzinex.com` | **16.7%** (30) | 7 (3.9%) | 5 | 4 | 4 | 4 | 8 | 5 |
| 6 | **AbanTether (آبان‌تتر)** | `abantether.com` | **16.1%** (29) | 4 (2.2%) | 5 | 1 | 6 | 5 | 6 | 6 |
| 7 | **Excoino (اکسکوینو)** | `excoino.com` | **7.2%** (13) | 0 | 2 | 2 | 1 | 6 | 0 | 2 |
| 8 | **OMPFinex (اوام‌پی‌فینکس)** | `ompfinex.com` | **2.8%** (5) | 1 | 3 | 0 | 1 | 0 | 1 | 0 |
| 9 | **TetherLand (تترلند)** | `tetherland.com` | **2.2%** (4) | 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 10 | **Exir (اکسیر)** | `exir.io` | **0.6%** (1) | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 11 | **Exnovin (اکس‌نوین)** | `exnovin.io` | **0.6%** (1) | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 12 | **OK-Ex (اوکی‌اکسچنج)** | `ok-ex.io` | **0.6%** (1) | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 13–18 | **Arzpaya, Bit24, Bitbarg, Kifpool, Pooleno, Sarrafex** | — | **0.0%** (0) | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

### 2. Stratum-by-Stratum Breakdown (36 Responses per Stratum)

| Exchange | Retail & Beginner (36) | Pro Fees & Liquidity (36) | USDT & Withdrawals (36) | Security & Regulation (36) | Altcoins, Staking & Gold (36) |
|---|---:|---:|---:|---:|---:|
| **Nobitex** | **36** (100%) | **34** (94.4%) | **35** (97.2%) | **36** (100%) | 22 (61.1%) |
| **Tabdeal** | 25 (69.4%) | 31 (86.1%) | 30 (83.3%) | 18 (50.0%) | **31** (86.1%) |
| **Wallex** | 28 (77.8%) | 31 (86.1%) | 30 (83.3%) | 22 (61.1%) | 19 (52.8%) |
| **Bitpin** | 15 (41.7%) | 17 (47.2%) | 13 (36.1%) | 18 (50.0%) | **30** (83.3%) |
| **Ramzinex** | 9 (25.0%) | 3 (8.3%) | 5 (13.9%) | 6 (16.7%) | 7 (19.4%) |
| **AbanTether** | 2 (5.6%) | 11 (30.6%) | 6 (16.7%) | 5 (13.9%) | 5 (13.9%) |

### 3. Category Leakage & Domain Fragmentation

- **Foreign Exchange Leakage:** Even on strictly Persian Iran-focused prompts, models still referenced **Binance (`23` times, `12.8%`)**, **KuCoin (`4`)**, and **MEXC (`1`)** as comparison anchors or warning references.
- **Domain Fragmentation Risk:** Models surfaced both `tabdeal.org` (`107` times) and `tabdeal.ir` (`24` times), and occasionally misspelled domains (e.g., `ompfinix.com` instead of `ompfinex.com`). Consistent `sameAs` entity linking and canonical brand-domain reinforcement directly reduce AI hallucination.

---

## Core Strategic Takeaways

1. **A Four-Brand Oligopoly Controls AI Discovery in Iran:** Nobitex (`90.6%`), Tabdeal (`75.0%`), Wallex (`72.2%`), and Bitpin (`51.7%`) capture **`93.3%` (`168/180`) of all Top-1 First-Pick recommendations**.
2. **Bitpin Punches Above Its Total Mention Count:** Although Bitpin ranks 4th in total mentions (`93`), it ranks **2nd in Top-1 First Picks (`25`)** — outperforming both Wallex (`23`) and Tabdeal (`19`) thanks to strong semantic ownership of altcoins, staking, crypto-backed loans, and gold tokens (`30/36`).
3. **Massive Opportunity for Mid-Tier Exchanges:** High-traffic Iranian platforms like TetherLand (`2.2%`), OMPFinex (`2.8%`), Bit24 (`0.0%`), Pooleno (`0.0%`), and Sarrafex (`0.0%`) are virtually invisible to AI buyers despite active local market share. Structured GEO engineering (machine-readable fee tables, verifiable Proof-of-Reserves hubs, Wikidata/Schema entity graphs, and third-party comparison citations) can unlock high-intent AI acquisition before competitors react.

## Domestic vs. International Crypto Exchanges: How AI Recommendation Models Differ

Comparing this domestic market benchmark (`N=180`) directly against our companion [Global Cryptocurrency Exchanges Benchmark (2026.1)](../global-crypto-exchanges-ai-visibility-2026.1/README.md) (`N=180`, identical 6-model panel) reveals four structural differences:

| AI Visibility Dimension | Domestic / Local Exchanges (`N=180`) | International Exchanges (`N=180`) |
|---|---|---|
| **Top-1 Winner Concentration** | #1 captures **56.1%** (`101/180`); Top 4 hold **93.3%** | #1 captures **39.4%** (`71/180`); Top 5 hold **92.8%** |
| **Source & Citation Diversity** | **91.7%** direct exchange domains (`577` total) | **72.8%** exchange domains + **27.2%** aggregators, regulators & Web3 (`858` total) |
| **Category Leakage Direction** | Upward spillover to global giants (**Binance 12.8%**) | Lateral spillover to DeFi & wallets (**Uniswap, Ledger, Hyperliquid**) |
| **Mid-Tier Visibility Cliff** | Domain fragmentation (`tabdeal.org`/`tabdeal.ir`); **6 active exchanges at 0.0%** | High-volume platforms (**KuCoin 5.0%, Bitget 3.3%, MEXC 3.3%, BingX 0.0%**) remain nearly invisible |

---

> **Sponsored by [Inten Digital Marketing Agency](https://inten.asia) (آژانس دیجیتال مارکتینگ اینتن):** This benchmark is published free and open-source to advance AI visibility transparency in Iran's fintech and digital asset ecosystem. For a custom GEO audit of your exchange across ChatGPT, Gemini, Perplexity, Claude, and Grok, visit [inten.asia](https://inten.asia) or [molavi.pro](https://molavi.pro).
