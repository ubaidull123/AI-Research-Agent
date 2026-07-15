from services.llm_service import openai
from prompts.summerize_prompt import SUMMRY_PROMPT

llm = openai()


def summarize_content(llm, content: str) -> str:
    if not content or not content.strip():
        return "No content available to summarize."

    prompt = SUMMRY_PROMPT.format(content=content)

    response = llm.invoke(prompt)

    if hasattr(response, "content"):
        return response.content

    return str(response)


def summerize_node(state):
    content = state["content"]

    summary = summarize_content(llm, content )

    return {
        "summary": summary
    }