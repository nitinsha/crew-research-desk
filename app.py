# app.py
import streamlit as st
from dotenv import load_dotenv
from crew import run_crew

load_dotenv()

st.set_page_config(page_title="CrewBrief", page_icon="📰")
st.title("📰 Crew Research Desk")
st.caption("Researcher, Writer, and Content Lead — a small AI team that ships a publish-ready article.")

topic = st.text_input("Topic", placeholder="e.g. AI agent adoption in Indian IT services companies")

if st.button("Generate Article", type="primary", disabled=not topic):
    with st.spinner("Researching, writing, and reviewing..."):
        try:
            article = run_crew(topic)
            st.success("Done")
            st.markdown(article)
            st.download_button("Download as .md", article, file_name=f"{topic[:40]}.md")
        except Exception as e:
            st.error(f"Something went wrong: {e}")