#!/bin/bash
# Chat with a locally-running Step 3.5 Flash instance
#
# Works with llama.cpp server, vLLM, or SGLang
# Usage: bash examples/curl/local_server.sh

LOCAL_URL="${1:-http://localhost:8080}"

curl "$LOCAL_URL/v1/chat/completions" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "step-3.5-flash",
    "messages": [
      {"role": "user", "content": "Hello! What can you do?"}
    ],
    "temperature": 0.6,
    "top_p": 0.95
  }'
