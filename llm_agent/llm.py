# llm_agent/llm.py
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load .env
load_dotenv()

# Initialize client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def call_llm(prompt: str, temperature: float = 0.3, max_tokens: int = 500):
    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        max_tokens=max_tokens
    )
    # The response is a nested structure; get the content of the first message
    return response.choices[0].message.content

def summarize_paper(title, abstract):
    prompt = f"""
    Summarize this research paper clearly and concisely.

    Title: {title}
    Abstract: {abstract}

    Provide:
    - 1–2 sentence summary
    - Key contribution
    - Why it matters
    """

    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )

    return response.choices[0].message.content
