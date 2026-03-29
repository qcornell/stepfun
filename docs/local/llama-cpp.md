# Running Step 3.5 Flash Locally with llama.cpp

> Run a 196B-parameter model on your Mac, NVIDIA, or AMD machine. No cloud, no API key, completely free.

## Hardware Requirements

| Component | Minimum | Recommended |
|---|---|---|
| **RAM/VRAM** | 120GB | 128GB |
| **Storage** | 115GB free | 130GB free |
| **Tested Platforms** | Mac Studio M4 Max, DGX Spark, AMD Ryzen AI Max+ 395 | Any 128GB+ unified memory system |

### Validated Hardware

- **Mac Studio M4 Max (128GB unified):** ~20 tok/s generation
- **NVIDIA DGX Spark (128GB):** ~20 tok/s with CUDA
- **AMD Ryzen AI Max+ 395 (128GB):** Vulkan backend

## Step-by-Step Setup

### 1. Clone and Build llama.cpp

```bash
git clone https://github.com/ggml-org/llama.cpp
cd llama.cpp
```

**Mac (Metal):**
```bash
cmake -S . -B build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_METAL=ON \
  -DGGML_ACCELERATE=ON \
  -DLLAMA_BUILD_EXAMPLES=ON \
  -DLLAMA_BUILD_COMMON=ON \
  -DGGML_LTO=ON
cmake --build build -j8
```

**NVIDIA (CUDA):**
```bash
cmake -S . -B build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CUDA=ON \
  -DGGML_CUDA_GRAPHS=ON \
  -DLLAMA_CURL=OFF \
  -DLLAMA_BUILD_EXAMPLES=ON \
  -DLLAMA_BUILD_COMMON=ON
cmake --build build -j8
```

**AMD Windows (Vulkan):**
```bash
cmake -S . -B build \
  -DCMAKE_BUILD_TYPE=Release \
  -DLLAMA_CURL=OFF \
  -DGGML_OPENMP=ON \
  -DGGML_VULKAN=ON
cmake --build build -j8
```

### 2. Download the GGUF Weights

The Q4_K_S quantized model is ~111.5 GB split across 12 shards.

**Option A: Use the download script (recommended)**
```bash
# From the repo root
pip install -U huggingface_hub
python scripts/download_gguf.py
```

**Option B: Use huggingface-cli directly**
```bash
pip install -U huggingface_hub
huggingface-cli download stepfun-ai/Step-3.5-Flash-GGUF-Q4_K_S \
  --local-dir ./models \
  --local-dir-use-symlinks False
```

**Option C: Manual download**

Download all `.gguf` shard files from:
https://huggingface.co/stepfun-ai/Step-3.5-Flash-GGUF-Q4_K_S/tree/main

Place them in a `models/` directory.

### 3. Run Inference

**Interactive chat:**
```bash
./llama.cpp/build/bin/llama-cli \
  -m models/step3.5_flash_Q4_K_S.gguf \
  -c 16384 \
  -b 2048 \
  -ub 2048 \
  -fa on \
  --temp 0.6 \
  -p "What is the meaning of life?"
```

**With longer context (up to 256K):**
```bash
./llama.cpp/build/bin/llama-cli \
  -m models/step3.5_flash_Q4_K_S.gguf \
  -c 65536 \
  -b 2048 \
  -ub 2048 \
  -fa on \
  --temp 0.6 \
  -p "Summarize this document: ..."
```

**OpenAI-compatible server mode:**
```bash
./llama.cpp/build/bin/llama-server \
  -m models/step3.5_flash_Q4_K_S.gguf \
  -c 16384 \
  -b 2048 \
  -ub 2048 \
  -fa on \
  --host 0.0.0.0 \
  --port 8080
```

Then use any OpenAI-compatible client:
```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8080/v1", api_key="not-needed")
resp = client.chat.completions.create(
    model="step-3.5-flash",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(resp.choices[0].message.content)
```

### 4. Benchmark Performance

```bash
./llama.cpp/build/bin/llama-batched-bench \
  -m models/step3.5_flash_Q4_K_S.gguf \
  -c 32768 \
  -b 2048 \
  -ub 2048 \
  -npp 0,2048,8192,16384,32768 \
  -ntg 128 \
  -npl 1
```

## Parameter Reference

| Flag | Purpose | Recommended |
|---|---|---|
| `-c` | Context size (tokens) | 16384 (default), up to 256K |
| `-b` | Batch size | 2048 |
| `-ub` | Micro-batch size | 2048 |
| `-fa on` | Flash attention | Always enable |
| `--temp` | Temperature | 0.6 (chat), 1.0 (reasoning) |
| `--top-p` | Top-P sampling | 0.95 |

## Troubleshooting

### "Out of memory"
- The Q4_K_S model needs ~120GB. Reduce context size (`-c 8192`) if tight on memory.
- Close other applications to free unified memory.

### Slow generation
- Ensure you built with the correct GPU backend (`METAL`, `CUDA`, or `VULKAN`).
- Check that flash attention is enabled (`-fa on`).
- Try reducing context size.

### "File not found" for GGUF
- The model is split across multiple `.gguf` shard files. llama.cpp will auto-detect shards if they're in the same directory. Point `-m` at the first shard or the main file.

## Important Note

> The `llama.cpp/` folder in the official Step-3.5-Flash GitHub repo is **obsolete**. Always use the latest official llama.cpp from `https://github.com/ggml-org/llama.cpp`.

## Links

- [GGUF Weights on HuggingFace](https://huggingface.co/stepfun-ai/Step-3.5-Flash-GGUF-Q4_K_S)
- [llama.cpp GitHub](https://github.com/ggml-org/llama.cpp)
- [Model Overview](../models/step-3.5-flash.md)
