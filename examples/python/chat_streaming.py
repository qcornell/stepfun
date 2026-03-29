"""
Streaming chat with Step 3.5 Flash.

Setup:
    pip install openai
    export OPENROUTER_API_KEY="sk-or-..."

Usage:
    python examples/python/chat_streaming.py
"""

from openai import OpenAI
import os

client = OpenAI(
    api_key=os.environ["OPENROUTER_API_KEY"],
    base_url="https://openrouter.ai/api/v1",
)

stream = client.chat.completions.create(
    model="stepfun/step-3.5-flash:free",
    messages=[
        {"role": "user", "content": "Write a haiku about programming."},
    ],
    stream=True,
    temperature=0.6,
    top_p=0.95,
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()
