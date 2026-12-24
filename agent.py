from datetime import date

from crewai import LLM, Agent, Crew, Process, Task
from crewai.tools import tool
from ddgs import DDGS


@tool("DuckDuckGo Search", max_usage_count=3)
def web_search(query: str) -> str:
    """Search the web with DuckDuckGo. Input is a short search query."""
    try:
        results = DDGS().text(query, max_results=5)
    except Exception as error:
        return f"Search failed: {error}"

    if not results:
        return "No results found."

    text = ""
    for item in results:
        # keep snippets short so we stay inside Groq's free token limit
        text += f"Title: {item['title']}\n"
        text += f"Link: {item['href']}\n"
        text += f"Summary: {item['body'][:300]}\n\n"
    return text


def write_report(topic: str, api_key: str) -> str:
    """Run the research agent and return the report as Markdown."""
    # The first "openai/" tells CrewAI to use the OpenAI-style connection.
    # The rest is the model name that Groq expects.
    llm = LLM(
        model="openai/openai/gpt-oss-120b",
        base_url="https://api.groq.com/openai/v1",
        api_key=api_key,
        temperature=0.3,
        max_tokens=3000,
    )

    researcher = Agent(
        role="Research Analyst",
        goal="Research a topic on the web and write a clear, accurate report",
        backstory="You are a careful researcher. You only state facts that "
        "your search results support, and you always list your sources.",
        tools=[web_search],
        llm=llm,
        max_iter=5,
        max_rpm=8,
        verbose=True,
    )

    task = Task(
        description=(
            "Research this topic: {topic}\n"
            "Today's date is {today}.\n"
            "Use the search tool 2 or 3 times with different queries, "
            "then write the report. Do not invent facts or links."
        ),
        expected_output=(
            "A Markdown report of about 500 to 700 words with these parts: "
            "Title, Introduction, Key Findings, Challenges, Conclusion and "
            "Sources (only links returned by the search tool)."
        ),
        agent=researcher,
    )

    crew = Crew(agents=[researcher], tasks=[task], process=Process.sequential)
    result = crew.kickoff(inputs={"topic": topic, "today": str(date.today())})
    return result.raw
