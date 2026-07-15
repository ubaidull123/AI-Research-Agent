from services.llm_service import openai
from prompts.report_prompt import REPORT_PROMPT

llm = openai()


def build_report_tool(summary: str):
    if not summary or not summary.strip():
        return "No summary available to build report."

    prompt = REPORT_PROMPT.format(content=summary)

    print("Building Report...!")

    response = llm.invoke(prompt)

    if hasattr(response, "content"):
        return response.content

    return str(response)


def generate_report_node(state):
    summary = state["summary"]

    report = build_report_tool(summary)

    return {
        "report": report
    }