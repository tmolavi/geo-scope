#!/usr/bin/env python3
"""
Global Cryptocurrency Exchanges AI Visibility Benchmark (2026.1)
Sponsored by Inten Digital Marketing Agency (inten.asia/en)

Runs 30 unbranded English queries across 6 frontier & live-search models
via Hamzad AI Gateway with X-Fallback-Allowed: false (Zero-Silent Fallback).
"""

import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import time
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

BENCHMARK_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BENCHMARK_DIR / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

GATEWAY_MODELS = [
    ("openai_gpt4o_mini", "gpt-4o-mini"),
    ("gemini_flash_lite", "gemini-flash-lite-latest"),
    ("perplexity_sonar", "perplexity/sonar"),
    ("claude_sonnet_4_6", "anthropic/claude-sonnet-4.6"),
    ("grok_4_20", "x-ai/grok-4.20"),
    ("llama_3_3_70b", "@cf/meta/llama-3.3-70b-instruct-fp8-fast"),
]

BUCKET_RULES = {
    "global_crypto_exchanges": (
        "binance.com", "binance.us", "coinbase.com", "kraken.com", "okx.com",
        "bybit.com", "kucoin.com", "bitget.com", "gate.io", "crypto.com",
        "mexc.com", "gemini.com", "bitstamp.net", "bitfinex.com", "htx.com",
        "bingx.com", "robinhood.com", "upbit.com", "deribit.com", "bitpanda.com",
        "bitvavo.com", "whitebit.com", "phemex.com", "lbank.com", "coinex.com",
    ),
    "crypto_media_review_sites": (
        "coindesk.com", "cointelegraph.com", "decrypt.co", "theblock.co", "blockworks.co",
        "nerdwallet.com", "forbes.com", "investopedia.com", "bankrate.com", "businessinsider.com",
        "cryptonews.com", "beincrypto.com", "coinbureau.com", "bitdegree.org", "finder.com",
        "99bitcoins.com", "cryptopotato.com", "ambcrypto.com", "dlnews.com", "milkroad.com",
        "koinly.io", "cointracker.io",
    ),
    "data_security_aggregators": (
        "coinmarketcap.com", "coingecko.com", "defillama.com", "cer.live", "certik.com",
        "kaiko.com", "ccdata.io", "nansen.ai", "arkhamintelligence.com", "tradingview.com",
    ),
    "regulators_official": (
        "sec.gov", "cftc.gov", "esma.europa.eu", "fca.org.uk", "vara.ae",
        "mas.gov.sg", "finma.ch", "nydfs.gov", "dfs.ny.gov",
    ),
    "dex_web3_wallets": (
        "uniswap.org", "hyperliquid.xyz", "dydx.exchange", "pancakeswap.finance",
        "ledger.com", "trezor.io", "metamask.io", "phantom.app", "etoro.com", "revolut.com",
    ),
    "ugc_forums_social": (
        "reddit.com", "github.com", "medium.com", "youtube.com", "x.com",
        "twitter.com", "trustpilot.com", "quora.com", "substack.com",
    ),
}

URL_RE = re.compile(r"https?://[^\s\)\]>\"'`]+")
DOMAIN_RE = re.compile(
    r"\b([a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)*\.(?:com|org|net|io|co|ae|uk|sg|ch|gov|xyz|live|ai|finance|exchange|app))\b",
    re.IGNORECASE,
)


def normalize_domain(raw: str) -> str:
    raw = raw.strip().rstrip(".,;:!?)\"'`")
    if not raw.startswith("http"):
        raw = "https://" + raw
    host = (urlparse(raw).hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    return host


def classify_domain(domain: str) -> str:
    for bucket, suffixes in BUCKET_RULES.items():
        for suffix in suffixes:
            if domain == suffix or domain.endswith("." + suffix):
                return bucket
    return "independent_other_sites"


def extract_domains(text: str, citations: list[str]) -> list[str]:
    doms = []
    for u in citations or []:
        d = normalize_domain(u)
        if d:
            doms.append(d)
    for u in URL_RE.findall(text or ""):
        d = normalize_domain(u)
        if d:
            doms.append(d)
    for d in DOMAIN_RE.findall(text or ""):
        dl = d.lower()
        if not dl.endswith((".js", ".py", ".md", ".json", ".php", ".html", ".xml", ".css")):
            doms.append(dl[4:] if dl.startswith("www.") else dl)
    return list(dict.fromkeys(doms))


def find_entity_positions(text: str, entities: list[dict]) -> tuple[list[str], str | None]:
    low = (text or "").lower()
    found = []
    first_pos = None
    first_entity = None

    for ent in entities:
        earliest = None
        for alias in ent["aliases"]:
            na = alias.lower()
            if ent["id"] == "gemini_exchange" and na == "gemini":
                # Avoid false match with "Google Gemini" AI model
                for m in re.finditer(r"(?<![a-z0-9])gemini(?![a-z0-9])", low):
                    ctx = low[max(0, m.start() - 25): min(len(low), m.end() + 25)]
                    if "google gemini" in ctx or "gemini flash" in ctx or "gemini pro" in ctx:
                        continue
                    if earliest is None or m.start() < earliest:
                        earliest = m.start()
                        break
            else:
                m = re.search(r"(?<![a-z0-9])" + re.escape(na) + r"(?![a-z0-9])", low)
                if m and (earliest is None or m.start() < earliest):
                    earliest = m.start()
        if earliest is not None:
            found.append(ent["id"])
            if first_pos is None or earliest < first_pos:
                first_pos = earliest
                first_entity = ent["id"]

    return found, first_entity


def call_gateway(gateway_url: str, api_key: str, model_id: str, query: str) -> tuple[str | None, list[str], str | None, int]:
    t0 = time.perf_counter()
    payload = json.dumps({
        "model": model_id,
        "temperature": 0.2,
        "max_tokens": 850,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are an objective digital asset and fintech researcher. "
                    "Answer accurately, name specific cryptocurrency exchanges, and include official platform domains or authoritative sources where relevant."
                ),
            },
            {
                "role": "user",
                "content": query,
            },
        ],
    }).encode("utf-8")
    req = urllib.request.Request(
        gateway_url.rstrip("/") + "/v1/chat/completions",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
            "X-Fallback-Allowed": "false",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            text = data["choices"][0]["message"]["content"]
            citations = data.get("citations") or []
            if not citations:
                sr = data.get("search_results") or []
                citations = [x.get("url") for x in sr if isinstance(x, dict) and x.get("url")]
            return text, citations, None, int((time.perf_counter() - t0) * 1000)
    except Exception as e:
        return None, [], str(e)[:220], int((time.perf_counter() - t0) * 1000)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gateway-url", default=os.getenv("HAMZAD_GATEWAY_URL", "http://127.0.0.1:8080"))
    ap.add_argument("--api-key", default=os.getenv("HERMES_INTEN_API_KEY", ""))
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--delay", type=float, default=0.8)
    ap.add_argument("--resume", action="store_true")
    args = ap.parse_args()

    if not args.api_key:
        raise SystemExit("Missing --api-key or HERMES_INTEN_API_KEY")

    prompts = [json.loads(line) for line in (BENCHMARK_DIR / "prompts.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    entities_data = json.loads((BENCHMARK_DIR / "entities.json").read_text(encoding="utf-8"))
    entities = entities_data["entities"]
    leakage_entities = entities_data.get("leakage_entities", [])

    existing = {}
    raw_path = RESULTS_DIR / "raw_completions.jsonl"
    if args.resume and raw_path.exists():
        for line in raw_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("ok"):
                existing[(r["prompt_id"], r["model_key"])] = r

    jobs = [(p, m_key, m_id) for p in prompts for (m_key, m_id) in GATEWAY_MODELS]
    pending = [j for j in jobs if (j[0]["id"], j[1]) not in existing]
    print(f"[GEO-SCOPE GLOBAL-CRYPTO] Total {len(jobs)} | Cached OK: {len(existing)} | Running: {len(pending)}", flush=True)

    def run_one(job):
        p, m_key, m_id = job
        if args.delay > 0:
            time.sleep(args.delay)
        text, citations, err, latency_ms = call_gateway(args.gateway_url, args.api_key, m_id, p["query"])
        if text is None and err and ("429" in err or "502" in err or "503" in err or "timed out" in err.lower()):
            time.sleep(6)
            text, citations, err, latency_ms = call_gateway(args.gateway_url, args.api_key, m_id, p["query"])
        domains = extract_domains(text or "", citations)
        matched_entities, first_pick = find_entity_positions(text or "", entities)
        leakage_matched, _ = find_entity_positions(text or "", leakage_entities)
        return {
            "prompt_id": p["id"],
            "stratum": p["stratum"],
            "model_key": m_key,
            "model_id": m_id,
            "ok": text is not None,
            "error": err,
            "latency_ms": latency_ms,
            "citations": citations,
            "domains": domains,
            "entities_mentioned": matched_entities,
            "top1_first_pick": first_pick,
            "leakage_mentioned": leakage_matched,
            "text": text,
        }

    records_map = dict(existing)
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        for idx, rec in enumerate(ex.map(run_one, pending), 1):
            records_map[(rec["prompt_id"], rec["model_key"])] = rec
            if idx % 15 == 0 or idx == len(pending):
                ok_n = sum(1 for r in records_map.values() if r["ok"])
                print(f"  Progress: {idx}/{len(pending)} newly run (total valid: {ok_n}/{len(jobs)})", flush=True)

    records = [records_map[(p["id"], m_key)] for (p, m_key, _) in jobs]
    with raw_path.open("w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    # Aggregate metrics
    valid = [r for r in records if r["ok"]]
    model_stats = {}
    bucket_counts = Counter()
    domain_counts = Counter()
    citation_domain_counts = Counter()
    entity_counts = Counter()
    top1_counts = Counter()
    leakage_counts = Counter()
    entity_by_model = defaultdict(Counter)
    entity_by_stratum = defaultdict(Counter)
    stratum_counts = Counter()

    for m_key, m_id in GATEWAY_MODELS:
        m_all = [r for r in records if r["model_key"] == m_key]
        m_ok = [r for r in m_all if r["ok"]]
        model_stats[m_key] = {
            "model_id": m_id,
            "valid": len(m_ok),
            "total": len(m_all),
            "errors": len(m_all) - len(m_ok),
            "domains_extracted": sum(len(r["domains"]) for r in m_ok),
            "live_citations": sum(len(r.get("citations") or []) for r in m_ok),
        }

    for r in valid:
        stratum_counts[r["stratum"]] += 1
        for d in r["domains"]:
            b = classify_domain(d)
            bucket_counts[b] += 1
            domain_counts[d] += 1
        for u in r.get("citations") or []:
            cd = normalize_domain(u)
            if cd:
                citation_domain_counts[cd] += 1
        for e in r["entities_mentioned"]:
            entity_counts[e] += 1
            entity_by_model[r["model_key"]][e] += 1
            entity_by_stratum[r["stratum"]][e] += 1
        if r.get("top1_first_pick"):
            top1_counts[r["top1_first_pick"]] += 1
        for le in r.get("leakage_mentioned") or []:
            leakage_counts[le] += 1

    total_attr = sum(bucket_counts.values()) or 1
    n_valid = len(valid) or 1

    ranked_entities = sorted(entities, key=lambda e: (-entity_counts[e["id"]], -top1_counts[e["id"]], e["id"]))
    metrics = {
        "benchmark_id": "global-crypto-exchanges-ai-visibility-2026.1",
        "sponsor": entities_data["sponsor"],
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_attempted": len(records),
        "total_valid": len(valid),
        "total_domains_extracted": sum(bucket_counts.values()),
        "total_live_citations": sum(len(r.get("citations") or []) for r in valid),
        "models": model_stats,
        "stratum_valid_counts": dict(stratum_counts),
        "bucket_pooled_counts": dict(bucket_counts),
        "bucket_pooled_pct": {k: round((v / total_attr) * 100, 2) for k, v in bucket_counts.items()},
        "top_domains": domain_counts.most_common(30),
        "top_live_citation_domains": citation_domain_counts.most_common(25),
        "entity_mentions": {
            e["id"]: {
                "name": e["name"],
                "domain": e["canonical_domain"],
                "segment": e["segment"],
                "mentions": entity_counts[e["id"]],
                "mention_rate_pct": round((entity_counts[e["id"]] / n_valid) * 100, 2),
                "top1_first_pick": top1_counts[e["id"]],
                "top1_rate_pct": round((top1_counts[e["id"]] / n_valid) * 100, 2),
                "by_model": {mk: entity_by_model[mk][e["id"]] for mk, _ in GATEWAY_MODELS},
                "by_stratum": {s: entity_by_stratum[s][e["id"]] for s in sorted(stratum_counts.keys())},
            }
            for e in ranked_entities
        },
        "category_leakage": {
            le["id"]: {
                "name": le["name"],
                "mentions": leakage_counts[le["id"]],
                "mention_rate_pct": round((leakage_counts[le["id"]] / n_valid) * 100, 2),
            }
            for le in leakage_entities
        },
    }
    metrics_path = RESULTS_DIR / "metrics.json"
    metrics_path.write_text(json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8")

    checksums = []
    for p in [BENCHMARK_DIR / "prompts.jsonl", BENCHMARK_DIR / "entities.json", raw_path, metrics_path]:
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        checksums.append(f"{h}  {p.relative_to(BENCHMARK_DIR)}")
    (RESULTS_DIR / "checksums.sha256").write_text("\n".join(checksums) + "\n", encoding="utf-8")

    print("[GEO-SCOPE GLOBAL-CRYPTO] DONE. Valid:", len(valid), "/", len(records))
    for e in ranked_entities[:12]:
        m = metrics["entity_mentions"][e["id"]]
        print(f"  {m['name']:24s} | {m['mention_rate_pct']:5.1f}% ({m['mentions']:3d}) | Top-1: {m['top1_first_pick']:3d}")


if __name__ == "__main__":
    main()
