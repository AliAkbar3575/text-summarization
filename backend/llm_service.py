import logging

from langchain_groq import ChatGroq

from backend.config import settings

logger = logging.getLogger(__name__)

llm = ChatGroq(
    model=settings.llm_model,
    temperature=settings.llm_temperature,
    api_key=settings.groq_api_key,
)


def summarize_text(text: str) -> str:
    SUMMARY_PROMPT = f"""
    You are a expert summarizer. Summarize this text using simple words, key words must be included.
    Here are the given text which should be summarized.
    Text:
    {text}
    """

    logger.info("Invoking LLM for summarization")
    output = llm.invoke(SUMMARY_PROMPT)
    logger.info("Summarization complete")

    return output.content
