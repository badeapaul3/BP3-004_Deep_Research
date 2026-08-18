from agents import Agent, ModelSettings, function_tool
from ddgs import DDGS
from dotenv import load_dotenv
import os

from model_config import gemini_model

load_dotenv(override=True)
SEARCH_RESULTS_PER_QUERY = int(os.getenv("SEARCH_RESULTS_PER_QUERY", "5"))

INSTRUCTIONS = """
You are a research assistant. Given a search term, you search the web for that term and 
produce a concise summary of the results. The summary must 2-3 paragraphs and less than 300 words.
Capture the main points and be succinct. Preserve the URLs of the most useful
sources so the report writer can cite them. Reply only with the summary.
"""


def search_ddgs(query: str) -> str:
    """Search the public web with DDGS and format results for the agent."""
    query = query.strip()
    if not query:
        return "Web search failed: the search query was empty."

    try:
        results = list(DDGS().text(query, max_results=SEARCH_RESULTS_PER_QUERY))
    except Exception as exc:
        return f"Web search failed: {exc}"

    if not results:
        return "No web search results were found."

    return "\n\n".join(
        f"{index}. {result.get('title', 'Untitled')}\n"
        f"URL: {result.get('href', '')}\n"
        f"Summary: {result.get('body', '')}"
        for index, result in enumerate(results, start=1)
    )


@function_tool
def free_web_search(query: str) -> str:
    """Search the public web and return the most relevant results."""
    return search_ddgs(query)


settings = ModelSettings(tool_choice="required")
tools = [free_web_search]

search_agent = Agent(
    name="Search Agent",
    instructions=INSTRUCTIONS,
    tools=tools,
    model=gemini_model,
    model_settings=settings,
)
