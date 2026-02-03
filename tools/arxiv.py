import arxiv

def search_arxiv_continuous_gw(max_results=10):
    """
    Search arXiv for papers with the phrase "continuous gravitational wave"
    in title or abstract.
    """
    client = arxiv.Client(page_size=max_results, delay_seconds=3)

    # Use quoted phrase for exact match
    search = arxiv.Search(
        query='"continuous gravitational wave"',
        max_results=max_results,
        sort_by=arxiv.SortCriterion.SubmittedDate
    )

    # Fetch results using the new API
    results = client.results(search)

    papers = []
    for result in results:
        papers.append({
            "title": result.title,
            "summary": result.summary,
            "url": result.entry_id
        })

    return papers

