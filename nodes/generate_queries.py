from services.llm_service import openai

import json

model = openai()

def query_tool(topic: str):
    """Generate multiple search queries for a topic"""

    prompt = f"""
You are a research assistant.

Generate 3-5 concise search queries for the following topic:

Topic: {topic}

Return ONLY a JSON list of strings.
Example:
["query 1", "query 2", "query 3"]
"""

    response = model.invoke(prompt)
    content = response.content

    
    if isinstance(content, list):
        content = " ".join([str(c) for c in content])

    content = str(content).strip()

    try:
        queries = json.loads(content)
        if isinstance(queries, list):
            return [str(q) for q in queries]
    except:
        pass

    
    return [q.strip() for q in content.split("\n") if q.strip()]


def generate_queries_node(state):
    topic = state["input"]

    queries = query_tool(topic)

    return {
        "queries": queries
    }