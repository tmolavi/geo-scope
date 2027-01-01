"""Tests for AI Answer vs. Training Crawler Access and Citation Gap Analyzer."""

from geo_scope.audit import (
    analyze_citation_gaps,
    analyze_robots_crawler_access,
)


def test_training_only_block_does_not_penalize_answer_score():
    robots = """
    User-agent: GPTBot
    User-agent: ClaudeBot
    User-agent: Google-Extended
    Disallow: /
    """
    report = analyze_robots_crawler_access(robots)
    assert report.blocked_answer_crawlers == []
    assert set(report.blocked_training_crawlers) == {"GPTBot", "ClaudeBot", "Google-Extended"}
    assert report.answer_access_score == 100
    assert report.to_dict()["ok"] is True


def test_wildcard_block_with_specific_allow_override():
    robots = """
    User-agent: *
    Disallow: /

    User-agent: OAI-SearchBot
    Allow: /

    User-agent: PerplexityBot
    Allow: /
    """
    report = analyze_robots_crawler_access(robots)
    assert report.wildcard_root_blocked is True
    assert "OAI-SearchBot" not in report.blocked_answer_crawlers
    assert "PerplexityBot" not in report.blocked_answer_crawlers
    assert "ChatGPT-User" in report.blocked_answer_crawlers
    assert "Claude-SearchBot" in report.blocked_answer_crawlers
    assert report.answer_access_score == 25


def test_citation_gaps_prioritizes_mentioned_without_citation():
    observations = [
        {
            "prompt": "بهترین سیستم سئو با هوش مصنوعی در ایران",
            "provider": "perplexity",
            "response_text": "اینتن یکی از سیستم های مطرح رشد دیجیتال است.",
            "cited_urls": [
                "https://competitor-a.ir/ai-seo",
                "https://blog.competitor-b.ir/guide",
            ],
        },
        {
            "prompt": "خدمات سئو شرکتی",
            "provider": "chatgpt",
            "brand_mentioned": True,
            "cited_urls": ["https://www.inten.asia/ai-seo"],
        },
        {
            "prompt": "ابزار ممیزی سئو رایگان",
            "provider": "gemini",
            "brand_mentioned": False,
            "cited_urls": ["https://competitor-a.ir/tools"],
        },
        {
            "prompt": "سئو چیست",
            "provider": "claude",
            "brand_mentioned": False,
            "cited_urls": [],
        },
    ]

    report = analyze_citation_gaps(
        brand_domains=["inten.asia"],
        observations=observations,
        brand_aliases=["اینتن", "inten"],
    )

    assert report.total_prompts == 4
    assert report.owned_cited_count == 1
    assert report.mentioned_without_citation_count == 1
    assert report.competitor_only_count == 1
    assert report.no_citations_count == 1
    assert round(report.citation_capture_rate, 4) == round(1 / 3, 4)
    assert report.items[0].status == "mentioned_without_citation"
    assert report.top_competing_domains[0] == {"domain": "competitor-a.ir", "citations": 2}
