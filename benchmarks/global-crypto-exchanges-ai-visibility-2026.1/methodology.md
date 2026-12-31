# Methodology — Global Cryptocurrency Exchanges AI Visibility Benchmark (2026.1)

- **Benchmark ID:** `global-crypto-exchanges-ai-visibility-2026.1`
- **Author:** Taghi Molavi ([molavi.pro](https://molavi.pro))
- **Sponsor:** [Inten Digital Marketing Agency](https://inten.asia/en) — published free and open-source for the global Web3 & digital asset industry.
- **Measurement Framework:** [GEO-Scope](https://github.com/tmolavi/geo-scope)

## 1. Zero-Prior Unbranded Prompt Design (30 English Queries × 5 Strata)

Every query in [`prompts.jsonl`](./prompts.jsonl) contains **zero brand names** and reflects authentic retail, professional, institutional, and regional buyer journeys.

| Stratum | Queries | Commercial & Technical Buyer Intent |
|---|---:|---|
| `retail_beginner_onramp` | 6 | Beginner safety, ACH/SEPA/Faster Payments fiat on-ramps, mobile UX, DCA, crypto cards, tax reporting |
| `pro_derivatives_liquidity` | 6 | Spot orderbook depth, perpetual futures & options, lowest maker/taker fees, prime brokerage & WebSocket APIs, copy/bot trading |
| `security_proof_of_reserves` | 6 | Cold storage & zero-hack history, Merkle-tree Proof of Reserves, multi-jurisdiction licenses, institutional custody & SOC 2 |
| `altcoins_web3_staking` | 6 | Altcoin/memecoin listing speed, native staking & earn, integrated Web3 wallets, launchpads, low-fee multi-chain stablecoins, crypto loans |
| `regional_compliance_p2p` | 6 | US regulated exchanges, EU MiCA + SEPA, MENA/Turkey/Asia USDT P2P, Dubai VARA licensed exchanges, non-US global liquidity |

## 2. Six-Model Frontier & Live-Search Panel (180 Balanced Observations)

Executed via Hamzad AI Gateway with `X-Fallback-Allowed: false` (Zero-Silent Fallback):

1. `openai_gpt4o_mini` (`gpt-4o-mini`)
2. `gemini_flash_lite` (`gemini-flash-lite-latest`)
3. `perplexity_sonar` (`perplexity/sonar` — live web search + structured citations)
4. `claude_sonnet_4_6` (`anthropic/claude-sonnet-4.6`)
5. `grok_4_20` (`x-ai/grok-4.20`)
6. `llama_3_3_70b` (`@cf/meta/llama-3.3-70b-instruct-fp8-fast`)

## 3. Scoring & Attribution Rules

1. **Entity Disambiguation:** Careful alias matching prevents collisions (e.g., excluding Google's Gemini AI model when measuring the **Gemini** crypto exchange by verifying exchange/crypto context or exact exchange naming).
2. **Top-1 First-Pick Rate:** Captures which global exchange is recommended first in every response.
3. **CEX-to-DEX & Wallet Leakage:** Tracks when AI engines recommend decentralized protocols (`Uniswap`, `Hyperliquid`, `dYdX`, `PancakeSwap`) or fintech/wallets (`eToro`, `Revolut`, `Ledger`, `MetaMask`) in response to centralized exchange queries.
4. **Live Web Grounding vs. Parametric Recall:** Separates Perplexity's real-time web citations from parametric LLM memory.
