#!/usr/bin/env python3
"""
Telegram Growth & SMM AI Visibility Benchmark (2026.1)
Runs 24 non-branded buyer & technical queries across 4 frontier/open-weight LLM routes
via Hamzad AI Gateway (zero silent fallback) and measures:
  1. Source attribution taxonomy (official docs, analytics, SMM panels, UGC, independent)
  2. Entity mention & domain co-occurrence rates across Telegram growth providers
  3. Stratum-level breakdown & cross-model coverage
"""

import argparse
import concurrent.futures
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
    ("openai_gpt4o", "gpt-4o"),
    ("openai_gpt4o_mini", "gpt-4o-mini"),
    ("gemini_flash_lite", "gemini-flash-lite-latest"),
    ("meta_llama_3_3_70b", "@cf/meta/llama-3.3-70b-instruct-fp8-fast"),
]

BUCKET_RULES = {
    "official_telegram_docs": ("telegram.org", "core.telegram.org", "fragment.com", "promote.telegram.org", "ton.org"),
    "telegram_analytics": ("tgstat.com", "tgstat.ru", "telemetr.io", "telemetr.me", "combot.org", "tlgrm.eu"),
    "smm_growth_providers": (
        "smmrz.com", "smmlaunch.com", "1xpanel.com", "smm.ist", "justanotherpanel.com",
        "peakerr.com", "membersgram.com", "smmfollows.com", "smmkings.com", "smmheaven.net",
        "bulqit.com", "socialpanel.io", "perfectpanel.com", "appsgeyser.com", "telega.io",
        "telega.in", "teleranks.com", "usesviral.com", "sidesmedia.com", "mediamister.com",
    ),
    "ugc_forums_blogs": ("reddit.com", "quora.com", "medium.com", "github.com", "dev.to", "substack.com", "stackoverflow.com"),
    "major_tech_marketing": (
        "techcrunch.com", "forbes.com", "hubspot.com", "semrush.com", "ahrefs.com",
        "hootsuite.com", "buffer.com", "sproutsocial.com", "searchenginejournal.com",
        "blackhatworld.com", "trustpilot.com", "g2.com",
    ),
}

URL_RE = re.compile(r"https?://[^\s\)\]>\"'`]+")
DOMAIN_RE = re.compile(
    r"\b([a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)*\.(?:com|org|net|io|pro|dev|ai|ist|ru|me|in|eu))\b",
    re.IGNORECASE,
)


def normalize_domain(raw: str) -> str:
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
    return "independent_niche_sites"


def extract_domains(text: str) -> list[str]:
    doms = []
    if not text:
        return doms
    for u in URL_RE.findall(text):
        d = normalize_domain(u)
        if d:
            doms.append(d)
    for d in DOMAIN_RE.findall(text):
        dl = d.lower()
        if not dl.endswith((".js", ".py", ".md", ".json", ".php", ".html", ".xml", ".css")):
            doms.append(dl[4:] if dl.startswith("www.") else dl)
    return list(dict.fromkeys(doms))


def call_gateway(gateway_url: str, api_key: str, model_id: str, query: str) -> tuple[str | None, str | None, int]:
    t0 = time.perf_counter()
    payload = json.dumps({
        "model": model_id,
        "temperature": 0.2,
        "max_tokens": 700,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are an objective digital marketing and Telegram growth researcher. "
                    "Answer accurately, include concrete platform names, official documentation URLs, "
                    "and known service domains where relevant."
                ),
            },
            {
                "role": "user",
                "content": query + " Be specific and mention concrete platforms, official documentation URLs, or known service domains where relevant.",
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
        with urllib.request.urlopen(req, timeout=45) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            text = data["choices"][0]["message"]["content"]
            return text, None, int((time.perf_counter() - t0) * 1000)
    except Exception as e:
        return None, str(e)[:220], int((time.perf_counter() - t0) * 1000)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gateway-url", default=os.getenv("HAMZAD_GATEWAY_URL", "http://127.0.0.1:8080"))
    ap.add_argument("--api-key", default=os.getenv("HERMES_INTEN_API_KEY", ""))
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--delay", type=float, default=2.2)
    ap.add_argument("--resume", action="store_true")
    args = ap.parse_args()

    if not args.api_key:
        raise SystemExit("Missing --api-key or HERMES_INTEN_API_KEY")

    prompts = [json.loads(line) for line in (BENCHMARK_DIR / "prompts.jsonl").read_text().splitlines() if line.strip()]
    entities_data = json.loads((BENCHMARK_DIR / "entities.json").read_text())
    entities = entities_data["entities"]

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
    print(f"[GEO-SCOPE] Total {len(jobs)} | Cached OK: {len(existing)} | Running: {len(pending)} (workers={args.workers}, delay={args.delay}s)...", flush=True)

    def run_one(job):
        p, m_key, m_id = job
        if args.delay > 0:
            time.sleep(args.delay)
        text, err, latency_ms = call_gateway(args.gateway_url, args.api_key, m_id, p["query"])
        if text is None and err and "429" in err:
            time.sleep(8)
            text, err, latency_ms = call_gateway(args.gateway_url, args.api_key, m_id, p["query"])
        domains = extract_domains(text or "")
        low = (text or "").lower()
        matched_entities = []
        for ent in entities:
            if any(re.search(r"(?<![a-z0-9])" + re.escape(a.lower()) + r"(?![a-z0-9])", low) for a in ent["aliases"]):
                matched_entities.append(ent["id"])
        return {
            "prompt_id": p["id"],
            "stratum": p["stratum"],
            "model_key": m_key,
            "model_id": m_id,
            "ok": text is not None,
            "error": err,
            "latency_ms": latency_ms,
            "domains": domains,
            "entities_mentioned": matched_entities,
            "text": text,
        }

    records_map = dict(existing)
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        for idx, rec in enumerate(ex.map(run_one, pending), 1):
            records_map[(rec["prompt_id"], rec["model_key"])] = rec
            if idx % 10 == 0 or idx == len(pending):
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
    entity_counts = Counter()
    entity_by_model = defaultdict(Counter)
    stratum_buckets = defaultdict(Counter)
    model_buckets = defaultdict(Counter)

    for m_key, m_id in GATEWAY_MODELS:
        m_all = [r for r in records if r["model_key"] == m_key]
        m_ok = [r for r in m_all if r["ok"]]
        m_doms = sum(len(r["domains"]) for r in m_ok)
        model_stats[m_key] = {
            "model_id": m_id,
            "valid": len(m_ok),
            "total": len(m_all),
            "errors": len(m_all) - len(m_ok),
            "attributions_extracted": m_doms,
        }

    for r in valid:
        for d in r["domains"]:
            b = classify_domain(d)
            bucket_counts[b] += 1
            domain_counts[d] += 1
            stratum_buckets[r["stratum"]][b] += 1
            model_buckets[r["model_key"]][b] += 1
        for e in r["entities_mentioned"]:
            entity_counts[e] += 1
            entity_by_model[r["model_key"]][e] += 1

    total_attr = sum(bucket_counts.values()) or 1
    high_cov_models = [k for k, v in model_stats.items() if v["total"] and (v["valid"] / v["total"]) >= 0.85]
    macro_bucket = {}
    for b in list(BUCKET_RULES.keys()) + ["independent_niche_sites"]:
        shares = []
        for mk in high_cov_models:
            mtot = sum(model_buckets[mk].values()) or 1
            shares.append(model_buckets[mk][b] / mtot)
        macro_bucket[b] = round((sum(shares) / len(shares)) * 100, 2) if shares else 0.0

    metrics = {
        "benchmark_id": "telegram-growth-smm-ai-visibility-2026.1",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_attempted": len(records),
        "total_valid": len(valid),
        "total_attributions": sum(bucket_counts.values()),
        "models": model_stats,
        "bucket_macro_avg_pct": macro_bucket,
        "bucket_pooled_counts": dict(bucket_counts),
        "bucket_pooled_pct": {k: round((v / total_attr) * 100, 2) for k, v in bucket_counts.items()},
        "top_domains": domain_counts.most_common(25),
        "entity_mentions": {
            e["id"]: {
                "name": e["name"],
                "domain": e["canonical_domain"],
                "segment": e["segment"],
                "mentions": entity_counts[e["id"]],
                "mention_rate_pct": round((entity_counts[e["id"]] / (len(valid) or 1)) * 100, 2),
                "by_model": {mk: entity_by_model[mk][e["id"]] for mk, _ in GATEWAY_MODELS},
            }
            for e in entities
        },
        "stratum_buckets": {s: dict(c) for s, c in stratum_buckets.items()},
    }
    (RESULTS_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8")
    print("[GEO-SCOPE] DONE. Metrics saved to", RESULTS_DIR / "metrics.json")
    print("TOP DOMAINS:", domain_counts.most_common(12))
    print("ENTITIES:", {k: v["mentions"] for k, v in metrics["entity_mentions"].items()})


if __name__ == "__main__":
    main()
