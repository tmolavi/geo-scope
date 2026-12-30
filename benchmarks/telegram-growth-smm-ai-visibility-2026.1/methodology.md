# Methodology — Telegram Growth & SMM AI Visibility Benchmark (`2026.1`)

## 1. Objective
Measure how frontier commercial LLMs and open-weight models answer **24 non-branded commercial and technical queries** in the **Telegram Growth, Global Search, Channel Boosts, and Direct SMM Provider** vertical—specifically tracking:
1. **Source Attribution Taxonomy:** What proportion of cited domains come from official Telegram documentation (`telegram.org`, `fragment.com`), analytics platforms (`tgstat.com`, `telemetr.io`), legacy multi-network SMM panels (`justanotherpanel.com`, `peakerr.com`, `smmlaunch.com`), Telegram-specialized providers (`smmrz.com`, `1xpanel.com`, `smm.ist`, `membersgram.com`), UGC/forums (`reddit.com`, `quora.com`, `medium.com`), or independent blogs/tools.
2. **Entity Mention & Co-occurrence Rates:** Which specific brands and domains are recalled parametrically across models when buyers ask non-branded discovery questions.
3. **Cross-Model Consistency & Refusal/Safety Behavior:** How different LLM families (OpenAI GPT-4o, GPT-4o-mini, Google Gemini Flash Lite, Meta Llama 3.3 70B) balance policy caveats with concrete entity recommendations.

## 2. Prompt Design (24 Non-Branded Queries · 4 Strata)
All 24 prompts in [`prompts.jsonl`](./prompts.jsonl) are strictly **non-branded with respect to emerging Telegram-first providers** (no prompt mentions `SMMRZ`, `SMM.ist`, or `Peakerr`). Queries are evenly stratified across 4 buyer-intent clusters (6 queries each):
- `telegram_premium_search`: Telegram Global Search ranking, Premium member weight, retention & drop rates.
- `channel_boosts_engagement`: Channel Boosts for Stories, safe post views/reactions, poll votes, Mini App bot starts.
- `direct_provider_crypto_api`: Direct source providers vs multi-hop resellers, USDT/TON crypto payments, PerfectPanel-compatible reseller APIs.
- `platform_analytics_safety`: TGStat/Telemetr spike detection, Telegram Ads vs third-party growth, shadowban risks, Fragment/Stars.

## 3. Execution Protocol
- **Gateway & Zero-Silent Fallback:** Executed via Hamzad AI Gateway with `temperature=0.2`, `max_tokens=700`, `n=1` per query per model, explicit model routing (`gpt-4o`, `gpt-4o-mini`, `gemini-flash-lite-latest`, `@cf/meta/llama-3.3-70b-instruct-fp8-fast`), and zero silent fallback.
- **Prompt Suffix:** Every prompt appends: `"Be specific and mention concrete platforms, official documentation URLs, or known service domains where relevant."`
- **Transparency & Limitations:** Parametric LLM responses reflect training cutoffs and safety policies rather than live web crawling unless search grounding is explicitly enabled. All raw completions are preserved verbatim in `results/raw_completions.jsonl` for independent auditing.
