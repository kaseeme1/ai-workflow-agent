"""
AI service — wraps Groq streaming with citation support.
Each chunk is sent as a Server-Sent Event to the frontend.
"""

from typing import Iterator
from groq import Groq
from ..core.config import settings

client = Groq(api_key=settings.groq_api_key)

SYSTEM_PROMPT = """You are a helpful AI assistant. When  you use information to answer a question,
cite your sources inline using [1], [2], etc. and list them at the end under a "Sources:" heading.
Be concise and accurate."""


def stream_answer(question: str) -> Iterator[str]:
    """Stream a cited answer from Groq."""
    stream = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
        stream=True,
    )

    for chunk in stream:
        text = chunk.choices[0].delta.content
        if text:
            yield text
