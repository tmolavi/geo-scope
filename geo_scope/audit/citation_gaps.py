"""Citation Gap Analyzer for GEO-Scope.

Identifies high-leverage AI visibility gaps across observed AI answers:
- mentioned_without_citation: AI names the brand but cites third-party/competitor URLs.
- competitor_only: Brand is absent while competitors are cited.
- owned_cited: Brand's own domain is directly cited.
- no_citations: Answer contains no cited URLs.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from typing import Any, Iterable
from urllib.parse import urlparse


def _normalize_domain(url_or_domain: str) -> str:
    raw = (url_or_domain or "").strip().lower()
    if not raw:
        return ""
    if "://" not in raw:
        raw = f"https://{raw}"
    host = (urlparse(raw).hostname or "").lower()
    return host[4:] if host.startswith("www.") else host


def _is_owned_url(url: str, owned_domains: set[str]) -> bool:
    host = _normalize_domain(url)
    if not host:
        return False
    return any(host == d or host.endswith(f".{d}") for d in owned_domains)


@dataclass
class CitationGapItem:
    prompt: str
    provider: str
    status: str  # owned_cited | mentioned_without_citation | competitor_only | no_citations
    brand_mentioned: bool
    owned_urls: list[str] = field(default_factory=list)
    competing_urls: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "prompt": self.prompt,
            "provider": self.provider,
            "status": self.status,
            "brand_mentioned": self.brand_mentioned,
            "owned_urls": self.owned_urls,
            "competing_urls": self.competing_urls,
        }


@dataclass
class CitationGapReport:
    brand_domains: list[str]
    total_prompts: int = 0
    owned_cited_count: int = 0
    mentioned_without_citation_count: int = 0
    competitor_only_count: int = 0
    no_citations_count: int = 0
    citation_capture_rate: float = 0.0
    top_competing_domains: list[dict[str, Any]] = field(default_factory=list)
    top_competing_urls: list[dict[str, Any]] = field(default_factory=list)
    items: list[CitationGapItem] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "brand_domains": self.brand_domains,
            "total_prompts": self.total_prompts,
            "owned_cited_count": self.owned_cited_count,
            "mentioned_without_citation_count": self.mentioned_without_citation_count,
            "competitor_only_count": self.competitor_only_count,
            "no_citations_count": self.no_citations_count,
            "citation_capture_rate": round(self.citation_capture_rate, 4),
            "top_competing_domains": self.top_competing_domains,
            "top_competing_urls": self.top_competing_urls,
            "items": [i.to_dict() for i in self.items],
        }


def analyze_citation_gaps(
    brand_domains: Iterable[str],
    observations: Iterable[dict[str, Any]],
    brand_aliases: Iterable[str] = (),
    top_n: int = 10,
) -> CitationGapReport:
    """Analyze AI answer observations to surface owned vs. competitor citation gaps.

    Each observation dict supports:
      - prompt (str)
      - provider (str, optional)
      - cited_urls (list[str], optional)
      - brand_mentioned (bool, optional — inferred from response_text + brand_aliases if omitted)
      - response_text (str, optional)
    """
    normalized_domains = sorted({d for raw in brand_domains if (d := _normalize_domain(raw))})
    owned_set = set(normalized_domains)
    aliases_lc = [a.strip().lower() for a in brand_aliases if a and a.strip()]

    items: list[CitationGapItem] = []
    competing_domain_counts: Counter[str] = Counter()
    competing_url_counts: Counter[str] = Counter()

    owned_cited_count = 0
    mentioned_no_cite_count = 0
    competitor_only_count = 0
    no_citations_count = 0

    for obs in observations:
        prompt = str(obs.get("prompt", "")).strip()
        provider = str(obs.get("provider", "unknown")).strip() or "unknown"
        cited_urls = [str(u).strip() for u in (obs.get("cited_urls") or []) if str(u).strip()]

        if "brand_mentioned" in obs and obs["brand_mentioned"] is not None:
            brand_mentioned = bool(obs["brand_mentioned"])
        else:
            text_lc = str(obs.get("response_text", "")).lower()
            brand_mentioned = any(alias in text_lc for alias in aliases_lc) if aliases_lc else False

        owned_urls = [u for u in cited_urls if _is_owned_url(u, owned_set)]
        competing_urls = [u for u in cited_urls if not _is_owned_url(u, owned_set)]

        for u in competing_urls:
            dom = _normalize_domain(u)
            if dom:
                competing_domain_counts[dom] += 1
            competing_url_counts[u] += 1

        if owned_urls:
            status = "owned_cited"
            owned_cited_count += 1
        elif brand_mentioned and competing_urls:
            status = "mentioned_without_citation"
            mentioned_no_cite_count += 1
        elif competing_urls:
            status = "competitor_only"
            competitor_only_count += 1
        else:
            status = "no_citations"
            no_citations_count += 1

        items.append(
            CitationGapItem(
                prompt=prompt,
                provider=provider,
                status=status,
                brand_mentioned=brand_mentioned,
                owned_urls=owned_urls,
                competing_urls=competing_urls,
            )
        )

    total = len(items)
    prompts_with_citations = total - no_citations_count
    capture_rate = (owned_cited_count / prompts_with_citations) if prompts_with_citations > 0 else 0.0

    # Sort items so highest-leverage gaps (mentioned_without_citation) appear first
    priority = {
        "mentioned_without_citation": 0,
        "competitor_only": 1,
        "no_citations": 2,
        "owned_cited": 3,
    }
    items.sort(key=lambda item: (priority.get(item.status, 9), -len(item.competing_urls), item.prompt))

    return CitationGapReport(
        brand_domains=normalized_domains,
        total_prompts=total,
        owned_cited_count=owned_cited_count,
        mentioned_without_citation_count=mentioned_no_cite_count,
        competitor_only_count=competitor_only_count,
        no_citations_count=no_citations_count,
        citation_capture_rate=capture_rate,
        top_competing_domains=[
            {"domain": dom, "citations": cnt}
            for dom, cnt in competing_domain_counts.most_common(top_n)
        ],
        top_competing_urls=[
            {"url": url, "citations": cnt}
            for url, cnt in competing_url_counts.most_common(top_n)
        ],
        items=items,
    )
