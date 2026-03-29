#!/bin/bash
# Basic chat with Step 3.5 Flash via StepFun API
#
# Setup: export STEP_API_KEY="your-key"
# Usage: bash examples/curl/chat_basic.sh

curl https://api.stepfun.ai/v1/chat/completions \
  -H "Authorization: Bearer $STEP_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "step-3.5-flash",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "Say hello in one sentence."}
    ],
    "temperature": 0.6,
    "top_p": 0.95
  }'
