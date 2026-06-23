import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st

from backend.llm_service import summarize_text

st.title("Text Summarizer")

user_text = st.text_area(
    label="Enter your text:",
    value="",
    height=150,
    max_chars=1000,
)

if st.button("Summarize"):
    if not user_text.strip():
        st.warning("Please enter some text to summarize.")
    else:
        with st.spinner("Summarizing..."):
            try:
                summary = summarize_text(user_text)
                st.success(summary)
            except Exception as e:
                st.error(f"Summarization failed: {e}")
