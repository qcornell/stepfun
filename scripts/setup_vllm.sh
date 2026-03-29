#!/bin/bash
# Quick setup script for vLLM with Step 3.5 Flash
#
# Usage:
#   chmod +x scripts/setup_vllm.sh
#   ./scripts/setup_vllm.sh [fp8|bf16]
#
# Requires: Docker or pip + NVIDIA GPUs (8× H100/A100 recommended)

set -euo pipefail

MODE="${1:-fp8}"

echo "========================================="
echo "Step 3.5 Flash — vLLM Setup ($MODE)"
echo "========================================="

# Check for NVIDIA GPUs
if ! command -v nvidia-smi &> /dev/null; then
    echo "WARNING: nvidia-smi not found. CUDA GPUs may not be available."
fi

# Docker or pip?
if command -v docker &> /dev/null; then
    echo "Docker detected. Using Docker deployment."
    echo ""

    echo "Pulling vLLM nightly image..."
    docker pull vllm/vllm-openai:nightly

    if [ "$MODE" = "fp8" ]; then
        MODEL="stepfun-ai/Step-3.5-Flash-FP8"
        EXTRA_FLAGS="--quantization fp8"
    else
        MODEL="stepfun-ai/Step-3.5-Flash"
        EXTRA_FLAGS=""
    fi

    echo ""
    echo "To start the server, run:"
    echo ""
    echo "  docker run --gpus all -p 8000:8000 \\"
    echo "    vllm/vllm-openai:nightly \\"
    echo "    --model $MODEL \\"
    echo "    --served-model-name step3p5-flash \\"
    echo "    --tensor-parallel-size 8 \\"
    echo "    --enable-expert-parallel \\"
    echo "    --disable-cascade-attn \\"
    echo "    --reasoning-parser step3p5 \\"
    echo "    --enable-auto-tool-choice \\"
    echo "    --tool-call-parser step3p5 \\"
    echo "    --hf-overrides '{\"num_nextn_predict_layers\": 1}' \\"
    echo "    --speculative_config '{\"method\": \"step3p5_mtp\", \"num_speculative_tokens\": 1}' \\"
    echo "    --trust-remote-code $EXTRA_FLAGS"

else
    echo "Docker not found. Using pip installation."
    echo ""

    echo "Installing vLLM nightly..."
    pip install -U vllm --pre \
        --index-url https://pypi.org/simple \
        --extra-index-url https://wheels.vllm.ai/nightly

    echo ""
    echo "vLLM installed. See docs/serving/vllm.md for launch commands."
fi

echo ""
echo "========================================="
echo "Setup complete!"
echo "See docs/serving/vllm.md for full docs."
echo "========================================="
