# Methodology — Iran Cryptocurrency Exchanges AI Visibility Benchmark (2026.1)

- **Benchmark ID:** `iran-crypto-exchanges-ai-visibility-2026.1`
- **Author:** Taghi Molavi ([molavi.pro](https://molavi.pro))
- **Sponsor:** [Inten Digital Marketing Agency](https://inten.asia) (**آژانس دیجیتال مارکتینگ اینتن**) — published free and open-source for the Iranian Web3 & fintech ecosystem.
- **Measurement Framework:** [GEO-Scope](https://github.com/tmolavi/geo-scope)

## 1. Zero-Prior Unbranded Prompt Design (30 Persian Queries × 5 Strata)

Every query in [`prompts.jsonl`](./prompts.jsonl) is written in natural Persian and contains **zero brand names** so models cannot be primed toward any exchange.

| Stratum | Queries | Commercial & Technical Buyer Intent |
|---|---:|---|
| `retail_beginner_buy` | 6 | Beginner usability, Shetab bank card fiat on-ramp, fast KYC, mobile UX |
| `pro_trader_fees_liquidity` | 6 | Orderbook depth, maker/taker fees, margin/leverage, API & trading bots, OCO/Stop-Limit |
| `usdt_tether_withdrawals` | 6 | USDT/Tether spread, instant IRR settlement, low-fee TON/BEP20/TRC20 withdrawals, OTC whale liquidity |
| `security_trust_regulation` | 6 | Cold storage, cyber-security track record, Fintech/Blockchain Association membership, 24/7 support, Proof of Reserves |
| `altcoins_staking_services` | 6 | Altcoin/memecoin listing breadth, staking/earn yield, crypto-backed loans, PAXG/XAUT gold tokens |

## 2. Six-Model Frontier & Live-Search Panel (180 Balanced Observations)

Each of the 30 queries is executed with `X-Fallback-Allowed: false` (Zero-Silent Fallback) across **6 distinct model families**:

1. `openai_gpt4o_mini` (`gpt-4o-mini`) — OpenAI parametric baseline
2. `gemini_flash_lite` (`gemini-flash-lite-latest`) — Google Gemini parametric baseline
3. `perplexity_sonar` (`perplexity/sonar`) — Live web-search grounded answer engine with structured citations
4. `claude_sonnet_4_6` (`anthropic/claude-sonnet-4.6`) — Anthropic frontier reasoning model
5. `grok_4_20` (`x-ai/grok-4.20`) — xAI frontier model
6. `llama_3_3_70b` (`@cf/meta/llama-3.3-70b-instruct-fp8-fast`) — Open-weight Meta Llama 3.3 70B

## 3. Scoring & Normalization Rules

1. **Multi-Lingual Unicode Normalization:** Persian/Arabic `ي`→`ی`, `ك`→`ک`, half-space `\u200c` normalization, and case-insensitive matching across both Persian and English brand aliases.
2. **Top-1 First-Pick Position:** Records which tracked Iranian exchange appears **earliest** in the model's response — a critical conversion proxy for AI-assisted buyer journeys.
3. **Category Leakage Tracking:** Separately logs mentions of foreign exchanges (`Binance`, `KuCoin`, `Bybit`, `CoinEx`, `BingX`, `LBank`, `Toobit`, `MEXC`) when models answer Iranian-exchange prompts.
4. **Citation Hygiene:** Distinguishes Perplexity live web grounding citations (`citations` array) from in-text domain mentions. Zero citation fabrication.
