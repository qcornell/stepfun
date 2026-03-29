# Step 3.5 Flash — Developer-Friendly Local Setup Guide

> **Run StepFun's Step 3.5 Flash locally for free.** Consolidated docs, runnable examples, and one-command local deployment.

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Model: Step 3.5 Flash](https://img.shields.io/badge/Model-Step_3.5_Flash-purple.svg)](https://huggingface.co/stepfun-ai/Step-3.5-Flash)

---

## What Is This?

StepFun's Step 3.5 Flash is an incredible open-source model — **196B total parameters, only 11B active per token** (MoE), 256K context, frontier-level reasoning and coding — but the official docs are scattered across HuggingFace, GitHub, blog posts, and API reference pages.

**This repo fixes that.** Everything you need in one place:

- 🏠 **Run locally** with llama.cpp (GGUF) on Mac, NVIDIA, or AMD hardware
- 🖥️ **Self-host** with vLLM or SGLang on GPU servers
- ☁️ **Use the API** via StepFun or OpenRouter (free tier available)
- 🛠️ **Runnable examples** in Python, cURL, and Node.js
- 📖 **Consolidated docs** — model specs, tool calling, reasoning, training

## Quick Navigation

| I want to... | Go to |
|---|---|
| Run locally on my Mac/PC | [Local with llama.cpp](docs/local/llama-cpp.md) |
| Self-host on GPU servers | [Serving with vLLM](docs/serving/vllm.md) |
| Use the cloud API | [API Quickstart](docs/api/stepfun-open-platform.md) |
| Understand the model | [Model Overview](docs/models/step-3.5-flash.md) |
| See code examples | [Examples](examples/) |
| Fine-tune with SFT data | [Training & Datasets](docs/training/steptronoss.md) |

## Hardware Requirements (Local / llama.cpp)

| Setup | VRAM/RAM | Speed | Notes |
|---|---|---|---|
| Mac Studio M4 Max 128GB | 128GB unified | ~20 tok/s | Recommended consumer option |
| NVIDIA DGX Spark | 128GB | ~20 tok/s | CUDA + INT4 GGUF |
| AMD Ryzen AI Max+ 395 | 128GB | ~15-20 tok/s | Vulkan backend |
| Multi-GPU (8× H100/A100) | 8× 80GB | 100-300 tok/s | Full bf16/fp8 via vLLM |

> **Minimum:** 120GB VRAM/unified memory for the Q4_K_S quantized model (~111.5 GB weights + ~7GB runtime overhead).

## 30-Second Quickstart (Local)

```bash
# 1. Clone this repo
git clone https://github.com/YOUR_USERNAME/stepfun-step3.5-flash.git
cd stepfun-step3.5-flash

# 2. Build llama.cpp
git clone https://github.com/ggml-org/llama.cpp
cd llama.cpp
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DGGML_METAL=ON  # Mac
# cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DGGML_CUDA=ON   # NVIDIA
# cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DGGML_VULKAN=ON # AMD
cmake --build build -j8
cd ..

# 3. Download the GGUF weights (~111.5 GB)
pip install -U huggingface_hub
python scripts/download_gguf.py

# 4. Run it!
./llama.cpp/build/bin/llama-cli \
  -m models/step3.5_flash_Q4_K_S.gguf \
  -c 16384 -b 2048 -ub 2048 -fa on \
  --temp 0.6 \
  -p "Explain quantum computing in simple terms."
```

## 30-Second Quickstart (API — Free)

```python
# pip install openai
from openai import OpenAI
import os

client = OpenAI(
    api_key=os.environ["OPENROUTER_API_KEY"],  # Free at openrouter.ai
    base_url="https://openrouter.ai/api/v1",
)

resp = client.chat.completions.create(
    model="stepfun/step-3.5-flash:free",
    messages=[{"role": "user", "content": "Hello! What can you do?"}],
)
print(resp.choices[0].message.content)
```

## Model at a Glance

| Spec | Value |
|---|---|
| Architecture | Sparse MoE Transformer |
| Total Parameters | 196.81B |
| Active Parameters | ~11B per token |
| Context Window | 256K tokens |
| Experts | 288 routed + 1 shared per layer, Top-8 routing |
| MTP | 3-way Multi-Token Prediction (4 tokens/forward pass) |
| License | Apache 2.0 |
| SWE-bench Verified | 74.4% |
| AIME 2025 | 97.3% |

## Repo Structure

```
stepfun-step3.5-flash/
├── README.md                          # You are here
├── LICENSE                            # Apache 2.0
├── docs/
│   ├── models/step-3.5-flash.md       # Model deep-dive
│   ├── api/
│   │   ├── stepfun-open-platform.md   # StepFun API docs
│   │   └── step-plan.md               # Step Plan integration
│   ├── serving/vllm.md                # vLLM + SGLang deployment
│   ├── local/llama-cpp.md             # Local inference guide
│   ├── training/steptronoss.md        # Training framework
│   └── datasets/step-3.5-flash-sft.md # SFT dataset (dual-licensed)
├── examples/
│   ├── python/                        # Python examples
│   ├── curl/                          # cURL examples
│   └── node/                          # Node.js examples
├── scripts/
│   ├── download_gguf.py               # Download GGUF weights
│   ├── download_model_cards.py        # Fetch HF model cards
│   └── setup_vllm.sh                  # vLLM quick setup
├── sources/
│   └── manifest.yaml                  # Canonical source URLs
├── third_party_licenses/
│   ├── APACHE-2.0.txt                 # Model weights license
│   └── NOTICES.md                     # Attribution notices
└── .github/workflows/
    └── link-check.yml                 # CI: broken link detection
```

## Licensing

- **Model weights & code:** Apache 2.0 (free for commercial use)
- **This repo:** Apache 2.0
- **SFT Dataset:** Dual-licensed Apache 2.0 + CC-BY-NC 2.0 (non-commercial constraint applies — [details](docs/datasets/step-3.5-flash-sft.md))
- **Hosted APIs:** Subject to provider terms ([StepFun](https://platform.stepfun.ai), [OpenRouter](https://openrouter.ai), [NVIDIA NIM](https://build.nvidia.com))

## Upstream Sources

This repo consolidates and paraphrases information from these official sources:

- [HuggingFace Model Card](https://huggingface.co/stepfun-ai/Step-3.5-Flash) (Apache 2.0)
- [Official GitHub](https://github.com/stepfun-ai/Step-3.5-Flash) (Apache 2.0)
- [StepFun Blog](https://static.stepfun.com/blog/step-3.5-flash/)
- [StepFun Platform Docs](https://platform.stepfun.ai/docs/en/overview/quickstart)
- [arXiv Technical Report](https://arxiv.org/abs/2602.10604)
- [vLLM Recipes](https://github.com/vllm-project/recipes) (Apache 2.0)

## Contributing

Found something outdated or wrong? PRs welcome. This repo aims to stay in sync with upstream — if StepFun updates their docs, we should too.

## Star History

If this saved you time, drop a ⭐. It helps others find it.
