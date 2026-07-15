from services.exa_service import exa

exa_search = exa()


def search_tool(query: str):
    """Search using Exa"""
    return exa_search.search(
        query=query,
        num_results=4,
        use_autoprompt=True,
        start_published_date="2026-01-01",
        type="auto"
    )


def search_web_node(state):
    queries = state["queries"]   

    all_urls = []

    for q in queries:
        result = search_tool(q)

        
        urls = [r.url for r in result.results if hasattr(r, "url")]

        all_urls.extend(urls)

    return {
        "urls": all_urls   
    }