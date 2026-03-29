# StepFun Open Platform API

> OpenAI-compatible API. Free tier available via OpenRouter.

## Providers

| Provider | Base URL | Pricing | Notes |
|---|---|---|---|
| **OpenRouter** (free) | `https://openrouter.ai/api/v1` | Free tier available | Model: `stepfun/step-3.5-flash:free` |
| **OpenRouter** (paid) | `https://openrouter.ai/api/v1` | Pay-per-token | Model: `stepfun/step-3.5-flash` |
| **StepFun** (Intl) | `https://api.stepfun.ai/v1` | Pay-per-token | Model: `step-3.5-flash` |
| **StepFun** (China) | `https://api.stepfun.com/v1` | Pay-per-token | Requires +86 phone |

## Setup

```bash
pip install --upgrade "openai>=1.0"
```

Set your API key:
```bash
# OpenRouter
export OPENROUTER_API_KEY="sk-or-..."

# StepFun
export STEP_API_KEY="your-stepfun-key"
```

## Basic Chat

### Python

```python
from openai import OpenAI
import os

# --- OpenRouter (free tier) ---
client = OpenAI(
    api_key=os.environ["OPENROUTER_API_KEY"],
    base_url="https://openrouter.ai/api/v1",
)

resp = client.chat.completions.create(
    model="stepfun/step-3.5-flash:free",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Say hello in one sentence."},
    ],
)
print(resp.choices[0].message.content)
```

```python
# --- StepFun Direct ---
client = OpenAI(
    api_key=os.environ["STEP_API_KEY"],
    base_url="https://api.stepfun.ai/v1",
)

resp = client.chat.completions.create(
    model="step-3.5-flash",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Say hello in one sentence."},
    ],
)
print(resp.choices[0].message.content)
```

### cURL

```bash
curl https://api.stepfun.ai/v1/chat/completions \
  -H "Authorization: Bearer $STEP_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "step-3.5-flash",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "Say hello in one sentence."}
    ]
  }'
```

### Node.js

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.STEP_API_KEY,
  baseURL: "https://api.stepfun.ai/v1",
});

const resp = await client.chat.completions.create({
  model: "step-3.5-flash",
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Say hello in one sentence." },
  ],
});

console.log(resp.choices[0].message.content);
```

## Streaming

```python
stream = client.chat.completions.create(
    model="step-3.5-flash",
    messages=[{"role": "user", "content": "Write a short poem."}],
    stream=True,
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()
```

## Tool Calling

```python
resp = client.chat.completions.create(
    model="step-3.5-flash",
    messages=[{"role": "user", "content": "What's (80+20)/5?"}],
    tools=[{
        "type": "function",
        "function": {
            "name": "Calculator",
            "description": "Basic arithmetic",
            "parameters": {
                "type": "object",
                "properties": {
                    "formula": {"type": "string", "description": "Math expression"}
                },
                "required": ["formula"]
            }
        }
    }],
)
print(resp.choices[0].message.tool_calls)
```

## Reasoning Output (DeepSeek-style)

Enable reasoning trace in the response:

```python
resp = client.chat.completions.create(
    model="step-3.5-flash",
    messages=[{"role": "user", "content": "Solve: If 3x + 7 = 22, what is x?"}],
    extra_body={
        "reasoning_format": {"type": "deepseek-style"}
    },
)
print(resp.choices[0].message.content)
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/v1/chat/completions` | Chat completion (streaming + non-streaming) |
| `GET` | `/v1/models` | List available models |

## Rate Limits & Terms

- **StepFun:** Subject to [StepFun Platform terms](https://platform.stepfun.ai/docs/en/step-plan/terms). API keys are for personal/organizational use — do not resell, transfer, or share access.
- **OpenRouter:** Subject to [OpenRouter terms](https://openrouter.ai/terms). Free tier has rate limits.
- **General:** Never commit API keys to repositories.

## Links

- [StepFun Platform](https://platform.stepfun.ai)
- [OpenRouter](https://openrouter.ai)
- [StepFun API Reference](https://platform.stepfun.ai/docs/en/api-reference/chat/chat-completion-create)
- [Model Overview](../models/step-3.5-flash.md)
