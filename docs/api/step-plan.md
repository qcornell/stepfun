# Step Plan Integration

> Use Step 3.5 Flash as a backend for AI coding tools, agents, and IDE integrations.

## What Is Step Plan?

Step Plan is StepFun's integration layer that provides an OpenAI-compatible endpoint specifically designed for tool and agent platforms. It uses a different base URL from the standard API.

## Base URL

```
https://api.stepfun.ai/step_plan/v1
```

## Configuration for Common Tools

### OpenClaw

See the [official OpenClaw cookbook](https://github.com/stepfun-ai/Step-3.5-Flash/blob/main/cookbooks/openclaw) for detailed setup.

Basic configuration — set Step 3.5 Flash as your provider:

```
Base URL: https://api.stepfun.ai/step_plan/v1
Model: step-3.5-flash
API Key: your-stepfun-api-key
```

### Claude Code

See the [Claude Code integration guide](https://github.com/stepfun-ai/Step-3.5-Flash/blob/main/cookbooks/claude-code-best-practices/README.en.md).

### Roo Code

See the [Roo Code integration guide](https://github.com/stepfun-ai/Step-3.5-Flash/blob/main/cookbooks/roo-code-integration-guide).

### General OpenAI-Compatible Setup

Any tool that accepts an OpenAI-compatible base URL can use Step Plan:

```python
from openai import OpenAI

client = OpenAI(
    api_key="your-stepfun-api-key",
    base_url="https://api.stepfun.ai/step_plan/v1",
)

# Use like any OpenAI-compatible endpoint
resp = client.chat.completions.create(
    model="step-3.5-flash",
    messages=[{"role": "user", "content": "Hello!"}],
)
```

## Step Plan vs Standard API

| Feature | Standard API | Step Plan |
|---|---|---|
| Base URL | `https://api.stepfun.ai/v1` | `https://api.stepfun.ai/step_plan/v1` |
| Use case | General chat, apps | Tool/agent integrations |
| Compatibility | OpenAI-compatible | OpenAI-compatible |
| Same API key | ✅ | ✅ |

## Terms

Step Plan usage is governed by the [StepFun Paid Service Agreement](https://platform.stepfun.ai/docs/en/step-plan/terms). Key restrictions:

- Services are for personal/organizational use of the account holder
- No resale, transfer, or sublicensing
- Do not circumvent quotas or rate limits

## Links

- [Step Plan Overview](https://platform.stepfun.ai/docs/en/step-plan/overview)
- [Step Plan Integrations](https://platform.stepfun.ai/docs/en/step-plan/integrations)
- [StepFun API Reference](../api/stepfun-open-platform.md)
