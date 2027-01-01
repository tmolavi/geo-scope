"""
Audit module for GEO-Scope.
Provides specialized audit tools including UGC Fresh Data Readiness,
AI Answer vs. Training Crawler Access, and Citation Gap Analysis.
"""

from geo_scope.audit.ai_crawler_access import (
    ANSWER_CRAWLERS,
    TRAINING_CRAWLERS,
    CrawlerAccessReport,
    analyze_robots_crawler_access,
)
from geo_scope.audit.citation_gaps import (
    CitationGapItem,
    CitationGapReport,
    analyze_citation_gaps,
)
from geo_scope.audit.rank_on_ai import (
    RankOnAIItem,
    RankOnAIReport,
    analyze_rank_on_ai,
)

__all__ = [
    "ANSWER_CRAWLERS",
    "TRAINING_CRAWLERS",
    "CrawlerAccessReport",
    "analyze_robots_crawler_access",
    "CitationGapItem",
    "CitationGapReport",
    "analyze_citation_gaps",
    "RankOnAIItem",
    "RankOnAIReport",
    "analyze_rank_on_ai",
]
