#!/bin/bash
# Tool calling with Step 3.5 Flash
#
# Setup: export STEP_API_KEY="your-key"
# Usage: bash examples/curl/tool_calling.sh

curl https://api.stepfun.ai/v1/chat/completions \
  -H "Authorization: Bearer $STEP_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "step-3.5-flash",
    "messages": [
      {"role": "user", "content": "Compute (80+20)/5."}
    ],
    "tools": [{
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
    }]
  }'
