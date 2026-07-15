def filter_sources_node(state):
    urls = state["urls"]

    
    filtered = []
    seen = set()

    for url in urls:
        if not isinstance(url, str):
            continue
        if url in seen:
            continue
        if not url.startswith("http"):
            continue

        seen.add(url)
        filtered.append(url)

    return {
        "filtered_urls": filtered
    }