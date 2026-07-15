from typing import TypedDict


class GraphState(TypedDict):
    input: str
    queries: list[str]
    urls: list[str]
    filtered_urls: list[str]
    content: str
    summary: str
    report: str

