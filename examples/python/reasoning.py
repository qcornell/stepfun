"""
Reasoning output (DeepSeek-style) with Step 3.5 Flash.

This enables the model to show its reasoning/thinking process.

Setup:
    pip install openai
    export STEP_API_KEY="your-key"

Usage:
    python examples/python/reasoning.py
"""

from openai import OpenAI
import os

client = OpenAI(
    api_key=os.environ["STEP_API_KEY"],
    base_url="https://api.stepfun.ai/v1",
)

resp = client.chat.completions.create(
    model="step-3.5-flash",
    messages=[
        {
            "role": "user",
            "content": "A farmer has 17 sheep. All but 9 die. How many sheep are left?",
        }
    ],
    temperature=1.0,
    top_p=0.95,
    extra_body={"reasoning_format": {"type": "deepseek-style"}},
)

print(resp.choices[0].message.content)
