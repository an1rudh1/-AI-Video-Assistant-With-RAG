import os
from langchain_groq import ChatGroq


def get_llm(temperature=0.3):
    return ChatGroq(
        model="openai/gpt-oss-120b",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=temperature,
    )