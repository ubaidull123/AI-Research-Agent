from services.exa_service import exa

exa_get_content = exa()


def get_content_tool(urls):
    print("Extracting Webpages...")

    response = exa_get_content.get_contents(
        urls=urls,
        text={"max_characters": 20000}
    )

    if not response or not response.results:
        return "No content found."

    combined_text = ""

    for i, item in enumerate(response.results, 1):
        url = getattr(item, "url", "Unknown URL")
        text = getattr(item, "text", "")

        if not text:
            continue

        combined_text += f"\nSource {i} ({url}):\n{text.strip()}\n"

    return combined_text.strip()


def extract_content_node(state):
    urls = state["filtered_urls"]

    content = get_content_tool(urls)

    return {
        "content": content
    }