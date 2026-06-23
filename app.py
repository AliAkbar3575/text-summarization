import streamlit as st

from backend.llm_service import summarize_text
from backend.config import settings

st.set_page_config(
    page_title="Text Summarizer",
    page_icon="📝",
    layout="centered",
)

st.markdown(
    """
    <style>
    .block-container { padding-top: 2rem; padding-bottom: 2rem; }
    .output-card {
        background: #f0f2f6;
        border-radius: 12px;
        padding: 1.5rem;
        margin-top: 1rem;
        border-left: 4px solid #4f46e5;
        color: #111827;
        font-size: 1rem;
        line-height: 1.6;
    }
    .output-card p { margin: 0; }
    @media (prefers-color-scheme: dark) {
        .output-card {
            background: #262730;
            color: #fafafa;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("📝 Text Summarizer")
st.markdown("Paste or type your text below and get a concise summary powered by Groq AI.")

with st.sidebar:
    st.header("⚙️ Settings")
    model = st.selectbox(
        "Model",
        options=["llama-3.1-8b-instant", "llama-3.3-70b-versatile", "mixtral-8x7b-32768"],
        index=0,
    )
    temperature = st.slider("Temperature", 0.0, 1.0, settings.llm_temperature, 0.05)
    st.divider()
    st.markdown("### How it works")
    st.markdown(
        "1. Enter your text\n"
        "2. Click **Summarize**\n"
        "3. Get a concise summary"
    )

col1, col2 = st.columns([6, 1])
with col1:
    user_text = st.text_area(
        label="Input text",
        placeholder="Paste the article, document, or content you want summarized...",
        height=180,
        max_chars=5000,
        label_visibility="collapsed",
    )
with col2:
    char_count = len(user_text)
    st.metric("Chars", f"{char_count}/{5000}" if char_count > 0 else "0/5000")

if st.button("Summarize", type="primary", use_container_width=True):
    if not user_text.strip():
        st.warning("Please enter some text to summarize.")
    else:
        with st.spinner("Summarizing..."):
            try:
                summary = summarize_text(user_text)
                st.markdown(
                    f'<div class="output-card"><p>{summary}</p></div>',
                    unsafe_allow_html=True,
                )
            except Exception as e:
                st.error(f"Summarization failed: {e}")

st.divider()
st.caption("Powered by [Groq](https://groq.com) · Built with [Streamlit](https://streamlit.io)")
