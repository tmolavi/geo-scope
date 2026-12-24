"""AI Bot Crawl-to-Citation Funnel Correlation for geo-scope.

Correlates three operational signals per URL/path:
1. Published/target URLs (and IndexNow push status)
2. AI Search Bot crawl hits (OAI-SearchBot, ChatGPT-User, PerplexityBot, Claude-SearchBot)
3. Observed AI answer citations from geo-scope benchmark runs
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Iterable
from urllib.parse import urlparse


def _normalize_path(url_or_path: str) -> str:
    raw = (url_or_path or "").strip()
    if not raw:
        return "/"
    if raw.startswith("http://") or raw.startswith("https://"):
        parsed = urlparse(raw)
        path = parsed.path or "/"
    else:
        path = raw if raw.startswith("/") else f"/{raw}"
    return path.rstrip("/") or "/"


@dataclass
class FunnelItem:
    path: str
    indexnow_pushed: bool = False
    search_bot_hits: int = 0
    cited_count: int = 0
    stage: str = "uncrawled"

    def to_dict(self) -> dict[str, Any]:
        return {
            "path": self.path,
            "indexnow_pushed": self.indexnow_pushed,
            "search_bot_hits": self.search_bot_hits,
            "cited_count": self.cited_count,
            "stage": self.stage,
        }


@dataclass
class AIBotFunnelReport:
    total_targets: int = 0
    pushed_count: int = 0
    crawled_count: int = 0
    cited_count: int = 0
    items: list[FunnelItem] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "total_targets": self.total_targets,
            "pushed_count": self.pushed_count,
            "crawled_count": self.crawled_count,
            "cited_count": self.cited_count,
            "items": [item.to_dict() for item in self.items],
        }


def correlate_crawl_and_citations(
    target_urls: Iterable[str],
    crawled_paths: dict[str, int] | None = None,
    cited_urls: dict[str, int] | None = None,
    pushed_urls: Iterable[str] | None = None,
) -> AIBotFunnelReport:
    """Build a per-URL Crawl-to-Citation funnel diagnostic."""
    norm_crawled: dict[str, int] = {}
    for p, hits in (crawled_paths or {}).items():
        np = _normalize_path(p)
        norm_crawled[np] = norm_crawled.get(np, 0) + int(hits)

    norm_cited: dict[str, int] = {}
    for u, cnt in (cited_urls or {}).items():
        np = _normalize_path(u)
        norm_cited[np] = norm_cited.get(np, 0) + int(cnt)

    norm_pushed = {_normalize_path(u) for u in (pushed_urls or [])}

    seen: set[str] = set()
    items: list[FunnelItem] = []
    for url in target_urls:
        path = _normalize_path(url)
        if path in seen:
            continue
        seen.add(path)

        pushed = path in norm_pushed
        hits = norm_crawled.get(path, 0)
        cited = norm_cited.get(path, 0)

        if cited > 0:
            stage = "cited"
        elif hits > 0:
            stage = "crawled_not_cited"
        elif pushed:
            stage = "pushed_awaiting_crawl"
        else:
            stage = "uncrawled"

        items.append(
            FunnelItem(
                path=path,
                indexnow_pushed=pushed,
                search_bot_hits=hits,
                cited_count=cited,
                stage=stage,
            )
        )

    return AIBotFunnelReport(
        total_targets=len(items),
        pushed_count=sum(1 for i in items if i.indexnow_pushed),
        crawled_count=sum(1 for i in items if i.search_bot_hits > 0),
        cited_count=sum(1 for i in items if i.cited_count > 0),
        items=items,
    )
