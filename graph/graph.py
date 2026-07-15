from langgraph.graph import StateGraph, END
from state.state import GraphState


from nodes.generate_queries import generate_queries_node
from nodes.search_web import search_web_node
from nodes.filter_sources import filter_sources_node
from nodes.extract_content import extract_content_node
from nodes.summerize import summerize_node
from nodes.generate_report import generate_report_node


builder = StateGraph(GraphState)


builder.add_node("generate_queries", generate_queries_node)
builder.add_node("search_web", search_web_node)
builder.add_node("filter_sources", filter_sources_node)
builder.add_node("extract_content", extract_content_node)
builder.add_node("summarize", summerize_node)
builder.add_node("generate_report", generate_report_node)


builder.set_entry_point("generate_queries")

builder.add_edge("generate_queries", "search_web")
builder.add_edge("search_web", "filter_sources")
builder.add_edge("filter_sources", "extract_content")
builder.add_edge("extract_content", "summarize")
builder.add_edge("summarize", "generate_report")
builder.add_edge("generate_report", END)


graph = builder.compile()