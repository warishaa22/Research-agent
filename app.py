import os

import streamlit as st

from agent import write_report

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")

st.title("🔎 AI Research Agent")
st.write("Enter a topic. The agent will search the web and write a report.")

# The key is read from Streamlit secrets, never written in the code
try:
    api_key = st.secrets["GROQ_API_KEY"]
except Exception:
    api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("GROQ_API_KEY is missing. Add it in your app's Secrets settings.")
    st.stop()

topic = st.text_input("Research topic", placeholder="e.g. AI in healthcare")

if st.button("Generate report", type="primary"):
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        with st.spinner("Researching... this can take a minute or two."):
            try:
                st.session_state.report = write_report(topic.strip(), api_key)
            except Exception as error:
                st.session_state.pop("report", None)
                st.error(f"Something went wrong: {error}")

# session_state keeps the report on screen after the download button is clicked
if "report" in st.session_state:
    st.markdown(st.session_state.report)
    st.download_button(
        "Download report",
        data=st.session_state.report,
        file_name="research_report.md",
        mime="text/markdown",
    )
