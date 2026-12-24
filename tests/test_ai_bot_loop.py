from geo_scope.ai_bot_loop import correlate_crawl_and_citations


def test_correlate_crawl_and_citations_stages():
    targets = [
        "https://molavi.pro/notes/what-is-geo",
        "https://molavi.pro/notes/sage-audit-three-pillars",
        "https://molavi.pro/notes/news-traffic-engine-newsroom-growth",
        "https://molavi.pro/notes/new-draft",
    ]
    report = correlate_crawl_and_citations(
        target_urls=targets,
        crawled_paths={
            "/notes/what-is-geo": 5,
            "/notes/sage-audit-three-pillars": 2,
        },
        cited_urls={
            "https://molavi.pro/notes/what-is-geo": 3,
        },
        pushed_urls=[
            "https://molavi.pro/notes/what-is-geo",
            "https://molavi.pro/notes/news-traffic-engine-newsroom-growth",
        ],
    )

    assert report.total_targets == 4
    assert report.pushed_count == 2
    assert report.crawled_count == 2
    assert report.cited_count == 1

    by_path = {item.path: item for item in report.items}
    assert by_path["/notes/what-is-geo"].stage == "cited"
    assert by_path["/notes/sage-audit-three-pillars"].stage == "crawled_not_cited"
    assert by_path["/notes/news-traffic-engine-newsroom-growth"].stage == "pushed_awaiting_crawl"
    assert by_path["/notes/new-draft"].stage == "uncrawled"
