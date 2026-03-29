"""
Basic chat with Step 3.5 Flash via OpenRouter (free tier).

Setup:
    pip install openai
    export OPENROUTER_API_KEY="sk-or-..."

Usage:
    python examples/python/chat_basic.py
"""

from openai import OpenAI
import os

client = OpenAI(
    api_key=os.environ["OPENROUTER_API_KEY"],
    base_url="https://openrouter.ai/api/v1",
)

resp = client.chat.completions.create(
    model="stepfun/step-3.5-flash:free",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain quantum computing in 3 sentences."},
    ],
    temperature=0.6,
    top_p=0.95,
)

print(resp.choices[0].message.content)
