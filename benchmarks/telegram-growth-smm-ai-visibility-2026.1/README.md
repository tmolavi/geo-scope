# Telegram Growth & Direct SMM Providers AI Visibility Benchmark (2026.1)

Empirical **GEO-Scope** benchmark measuring how frontier commercial LLMs and open-weight models (`GPT-4o`, `GPT-4o-mini`, `Gemini Flash Lite`, and `Llama 3.3 70B`) attribute sources and recall brands across **24 non-branded buyer and technical queries** covering **Telegram Global Search, Telegram Premium subscribers, Channel Boosts, crypto-native reseller APIs, and TGStat/Telemetr analytics**.

- **Author:** [Taqi Molavi](https://molavi.pro)
- **Research Write-ups:** [Molavi.pro (EN)](https://molavi.pro/research/telegram-growth-smm-ai-visibility-2026-1) · [فارسی](https://molavi.pro/fa/research/telegram-growth-smm-ai-visibility-2026-1) · [Türkçe](https://molavi.pro/tr/research/telegram-growth-smm-ai-visibility-2026-1) · [العربية](https://molavi.pro/ar/research/telegram-growth-smm-ai-visibility-2026-1) · [Azərbaycanca](https://molavi.pro/az/research/telegram-growth-smm-ai-visibility-2026-1)
- **Industry Partner Analysis:** [SMMRZ Telegram SMM AI Visibility Report (2026)](https://smmrz.com/telegram-smm-ai-visibility-benchmark-2026)
- **Methodology:** [`methodology.md`](./methodology.md)
- **Prompt Bank:** [`prompts.jsonl`](./prompts.jsonl) (24 queries across 4 strata)
- **Tracked Entities:** [`entities.json`](./entities.json) (10 ecosystem entities)
- **Raw Completions:** [`results/raw_completions.jsonl`](./results/raw_completions.jsonl)
- **Aggregated Metrics:** [`results/metrics.json`](./results/metrics.json)

---

## Key Findings (N = 91 Valid Completions / 96 Attempted · 496 Domain Attributions)

### 1. Source Attribution Taxonomy (Macro-Average vs. Pooled)

| Source Bucket | Macro-Avg (4 Models >=87.5%) | Pooled Share | Pooled Count |
|---|---:|---:|---:|
| **Independent Niche & Tool Sites** (`manychat.com`, `telega.io`, `chatfuel.com`, `h-supertools.com`, `coinpayments.net`, etc.) | **52.82%** | 53.43% | 265 |
| **Official Telegram Documentation** (`telegram.org`, `core.telegram.org`, `ads.telegram.org`, `fragment.com`) | **25.34%** | 25.20% | 125 |
| **Telegram Analytics Platforms** (`tgstat.com`, `telemetr.io`) | **9.22%** | 9.07% | 45 |
| **SMM Growth Providers** (`peakerr.com`, `smmkings.com`, `justanotherpanel.com`, `smmpanel.net`, etc.) | **8.13%** | 7.66% | 38 |
| **Major Tech & Marketing Media** (`ahrefs.com`, `hootsuite.com`, `buffer.com`, etc.) | **3.20%** | 3.23% | 16 |
| **UGC, Forums & Code Repos** (`github.com`, `stackoverflow.com`, `reddit.com`) | **1.31%** | 1.41% | 7 |

### 2. Brand & Entity Parametric Recall (Baseline `2026.1`)

| Entity | Canonical Domain | Segment | Mentions (N=91) | Mention Rate | GPT-4o | GPT-4o-mini | Gemini Flash Lite | Llama 3.3 70B |
|---|---|---|---:|---:|---:|---:|---:|---:|
| **Telegram Official** | `telegram.org` | Official Platform | 71 | **78.02%** | 18 | 19 | 15 | 19 |
| **TGStat** | `tgstat.com` | Telegram Analytics | 30 | **32.97%** | 7 | 9 | 7 | 7 |
| **Telemetr** | `telemetr.io` | Telegram Analytics | 18 | **19.78%** | 4 | 6 | 5 | 3 |
| **JustAnotherPanel** | `justanotherpanel.com` | Legacy Reseller Panel | 12 | **13.19%** | 2 | 5 | 4 | 1 |
| **Peakerr** | `peakerr.com` | General SMM Panel | 11 | **12.09%** | 1 | 6 | 4 | 0 |
| **1xPanel** | `1xpanel.com` | Telegram SMM Panel | 4 | **4.40%** | 1 | 1 | 1 | 1 |
| **Membersgram** | `membersgram.com` | Telegram Growth App | 4 | **4.40%** | 1 | 1 | 1 | 1 |
| **SMMRZ** | [`smmrz.com`](https://smmrz.com/) | Telegram Direct Provider | 0 | **0.00%** | 0 | 0 | 0 | 0 |
| **SMMLaunch** | `smmlaunch.com` | General SMM Panel | 0 | **0.00%** | 0 | 0 | 0 | 0 |
| **SMM.ist** | `smm.ist` | Telegram SMM Panel | 0 | **0.00%** | 0 | 0 | 0 | 0 |

### 3. Model Coverage & Zero-Silent Fallback Health

| Model Route (via Hamzad AI Gateway) | Valid / Total | Errors | Attributions Extracted |
|---|---:|---:|---:|
| `openai_gpt4o_mini` (`gpt-4o-mini`) | 24 / 24 (100.0%) | 0 | 125 |
| `gemini_flash_lite` (`gemini-flash-lite-latest`) | 23 / 24 (95.8%) | 1 | 95 |
| `meta_llama_3_3_70b` (`@cf/meta/llama-3.3-70b-instruct-fp8-fast`) | 23 / 24 (95.8%) | 1 | 138 |
| `openai_gpt4o` (`gpt-4o`) | 21 / 24 (87.5%) | 3 | 138 |

---

## Core Takeaway: The Parametric Visibility Gap for Modern Telegram-First Providers

1. **Legacy multi-network resellers still hold parametric memory:** `JustAnotherPanel` (`13.19%`) and `Peakerr` (`12.09%`) dominate ungrounded LLM answers purely due to historical pre-training footprint, even when buyers specifically ask for modern **Telegram Premium members**, **Channel Boosts**, or **USDT/TON crypto-native direct providers**.
2. **Modern Telegram-first providers start at `0.00%` parametric recall:** `SMMRZ` (`smmrz.com`), `SMMLaunch`, and `SMM.ist` are completely absent from parametric-only completions. Winning AI visibility in 2026 requires **search-grounded retrieval** (structured JSON-LD, empirical benchmarks, third-party editorial citations, and machine-readable API/pricing pages) rather than generic landing pages.
3. **Analytics & Official Docs anchor trust:** `telegram.org` (`78.02%`), `tgstat.com` (`32.97%`), and `telemetr.io` (`19.78%`) appear across every model family. Growth guides that explicitly reference TGStat/Telemetr retention curves and official Telegram Boost/Stars mechanics align directly with how LLMs verify authority.
