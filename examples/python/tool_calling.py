"""
Tool calling with Step 3.5 Flash.

Setup:
    pip install openai
    export STEP_API_KEY="your-key"

Usage:
    python examples/python/tool_calling.py
"""

import json
from openai import OpenAI
import os

client = OpenAI(
    api_key=os.environ["STEP_API_KEY"],
    base_url="https://api.stepfun.ai/v1",
)

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name, e.g. 'San Francisco'",
                    }
                },
                "required": ["city"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Evaluate a math expression",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "Math expression, e.g. '(80+20)/5'",
                    }
                },
                "required": ["expression"],
            },
        },
    },
]

resp = client.chat.completions.create(
    model="step-3.5-flash",
    messages=[
        {"role": "user", "content": "What's the weather in Tokyo and what's 42 * 17?"}
    ],
    tools=tools,
)

message = resp.choices[0].message

if message.tool_calls:
    print("Model wants to call tools:")
    for call in message.tool_calls:
        print(f"  → {call.function.name}({call.function.arguments})")
else:
    print(message.content)
