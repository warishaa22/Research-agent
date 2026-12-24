# AI Research Agent

A single CrewAI agent that searches DuckDuckGo and writes a research report.

**Tools:** CrewAI, Groq (openai/gpt-oss-120b), DuckDuckGo (ddgs), Streamlit

## Deploy on Streamlit Community Cloud
1. Upload these files to a GitHub repository.
2. On share.streamlit.io create a new app and choose `app.py`.
3. In Advanced settings pick Python 3.12 and add this secret:

   GROQ_API_KEY = "your_key_here"

Never upload your API key to GitHub.
