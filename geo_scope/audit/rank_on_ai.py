"""Rank-on-AI Brand Ordering Analyzer for GEO-Scope.

Measures where a target brand appears in ordered AI recommendations across
ChatGPT, Perplexity, Gemini, and Claude, and surfaces which competing brands
consistently outrank it.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from typing import Any, Iterable


def _norm(name: str) -> str:
    return " ".join((name or "").strip().lower().split())


@dataclass
class RankOnAIItem:
    prompt: str
    provider: str
    rank: int | None  # 1-based rank if recommended, None if absent
    total_recommended: int
    status: str  # ranked | absent
    outranking_brands: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "prompt": self.prompt,
            "provider": self.provider,
            "rank": self.rank,
            "total_recommended": self.total_recommended,
            "status": self.status,
            "outranking_brands": self.outranking_brands,
        }


@dataclass
class RankOnAIReport:
    brand_aliases: list[str]
    total_answers: int = 0
    ranked_count: int = 0
    top1_count: int = 0
    top3_count: int = 0
    average_rank: float | None = None
    top1_share: float = 0.0
    top3_share: float = 0.0
    top_outranking_brands: list[dict[str, Any]] = field(default_factory=list)
    items: list[RankOnAIItem] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "brand_aliases": self.brand_aliases,
            "total_answers": self.total_answers,
            "ranked_count": self.ranked_count,
            "top1_count": self.top1_count,
            "top3_count": self.top3_count,
            "average_rank": round(self.average_rank, 2) if self.average_rank is not None else None,
            "top1_share": round(self.top1_share, 4),
            "top3_share": round(self.top3_share, 4),
            "top_outranking_brands": self.top_outranking_brands,
            "items": [i.to_dict() for i in self.items],
        }


def _extract_ordered_brands(
    response_text: str,
    candidate_brands: Iterable[str],
) -> list[str]:
    """Infer recommendation order by first appearance position in response_text."""
    text_lc = (response_text or "").lower()
    found: list[tuple[int, str]] = []
    seen: set[str] = set()
    for brand in candidate_brands:
        b_clean = (brand or "").strip()
        b_lc = b_clean.lower()
        if not b_lc or b_lc in seen:
            continue
        idx = text_lc.find(b_lc)
        if idx != -1:
            seen.add(b_lc)
            found.append((idx, b_clean))
    found.sort(key=lambda pair: pair[0])
    return [name for _, name in found]


def analyze_rank_on_ai(
    brand_aliases: Iterable[str],
    observations: Iterable[dict[str, Any]],
    candidate_brands: Iterable[str] = (),
    top_n: int = 10,
) -> RankOnAIReport:
    """Compute ordered AI recommendation rank and top outranking competitors.

    Each observation dict supports:
      - prompt (str)
      - provider (str, optional)
      - recommended_brands (list[str], optional — ordered list of recommended brands)
      - response_text (str, optional — used with candidate_brands if recommended_brands omitted)
    """
    aliases_clean = [a.strip() for a in brand_aliases if a and a.strip()]
    alias_set = {_norm(a) for a in aliases_clean}
    all_candidates = list(dict.fromkeys([*aliases_clean, *(c.strip() for c in candidate_brands if c and c.strip())]))

    items: list[RankOnAIItem] = []
    outranking_counter: Counter[str] = Counter()
    ranks: list[int] = []
    top1_count = 0
    top3_count = 0

    for obs in observations:
        prompt = str(obs.get("prompt", "")).strip()
        provider = str(obs.get("provider", "unknown")).strip() or "unknown"

        raw_list = obs.get("recommended_brands")
        if raw_list is not None:
            ordered = [str(b).strip() for b in raw_list if str(b).strip()]
        else:
            ordered = _extract_ordered_brands(str(obs.get("response_text", "")), all_candidates)

        brand_rank: int | None = None
        for idx, b in enumerate(ordered, start=1):
            if _norm(b) in alias_set:
                brand_rank = idx
                break

        if brand_rank is not None:
            ranks.append(brand_rank)
            if brand_rank == 1:
                top1_count += 1
            if brand_rank <= 3:
                top3_count += 1
            outranking = ordered[: brand_rank - 1]
            status = "ranked"
        else:
            outranking = ordered
            status = "absent"

        for comp in outranking:
            if _norm(comp) not in alias_set:
                outranking_counter[comp] += 1

        items.append(
            RankOnAIItem(
                prompt=prompt,
                provider=provider,
                rank=brand_rank,
                total_recommended=len(ordered),
                status=status,
                outranking_brands=outranking,
            )
        )

    total = len(items)
    avg_rank = (sum(ranks) / len(ranks)) if ranks else None

    return RankOnAIReport(
        brand_aliases=aliases_clean,
        total_answers=total,
        ranked_count=len(ranks),
        top1_count=top1_count,
        top3_count=top3_count,
        average_rank=avg_rank,
        top1_share=(top1_count / total) if total else 0.0,
        top3_share=(top3_count / total) if total else 0.0,
        top_outranking_brands=[
            {"brand": b, "times_ahead": cnt}
            for b, cnt in outranking_counter.most_common(top_n)
        ],
        items=items,
    )
