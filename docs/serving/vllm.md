# Serving Step 3.5 Flash with vLLM & SGLang

> High-throughput GPU serving for production deployments. 100-300 tok/s on 8× H100.

## Requirements

- 8× NVIDIA H100/A100 (80GB each) or equivalent
- CUDA 12.x
- Python 3.10+

## vLLM Deployment

### Install vLLM

```bash
# Docker (recommended)
docker pull vllm/vllm-openai:nightly

# Or pip (nightly wheels)
pip install -U vllm --pre \
  --index-url https://pypi.org/simple \
  --extra-index-url https://wheels.vllm.ai/nightly
```

### Launch Server (FP8 — recommended for serving)

```bash
vllm serve stepfun-ai/Step-3.5-Flash-FP8 \
  --served-model-name step3p5-flash \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --disable-cascade-attn \
  --reasoning-parser step3p5 \
  --enable-auto-tool-choice \
  --tool-call-parser step3p5 \
  --hf-overrides '{"num_nextn_predict_layers": 1}' \
  --speculative_config '{"method": "step3p5_mtp", "num_speculative_tokens": 1}' \
  --trust-remote-code \
  --quantization fp8
```

### Launch Server (BF16 — full precision)

```bash
vllm serve stepfun-ai/Step-3.5-Flash \
  --served-model-name step3p5-flash \
  --tensor-parallel-size 8 \
  --enable-expert-parallel \
  --disable-cascade-attn \
  --reasoning-parser step3p5 \
  --enable-auto-tool-choice \
  --tool-call-parser step3p5 \
  --hf-overrides '{"num_nextn_predict_layers": 1}' \
  --speculative_config '{"method": "step3p5_mtp", "num_speculative_tokens": 1}' \
  --trust-remote-code
```

### Key Flags Explained

| Flag | Purpose |
|---|---|
| `--tensor-parallel-size 8` | Shard model across 8 GPUs |
| `--enable-expert-parallel` | Distribute MoE experts across GPUs |
| `--disable-cascade-attn` | Required for Step 3.5 Flash's SWA architecture |
| `--reasoning-parser step3p5` | Parse `<think>` reasoning blocks |
| `--tool-call-parser step3p5` | Parse Step 3.5 tool call format |
| `--trust-remote-code` | Required — model uses custom code |
| `--speculative_config ...` | Enable MTP-1 speculative decoding |

### vLLM Patch (v0.15.1 stable)

If you prefer the stable vLLM release over nightly, a compatibility patch is available in the [official Step-3.5-Flash repo](https://github.com/stepfun-ai/Step-3.5-Flash):

```bash
pip install -U vllm==0.15.1
cd /path/to/lib/python3.12/site-packages
git apply /path/to/step3.5_vllm_v0.15.1.patch
```

> **Note:** Full MTP-3 support is not yet in vLLM. Current setup uses MTP-1 (1 speculative token). A PR for full MTP-3 is in progress and will significantly boost throughput.

## SGLang Deployment

### Install SGLang

```bash
# Docker
docker pull lmsysorg/sglang:dev-pr-18084

# Or pip
pip install "sglang[all] @ git+https://github.com/sgl-project/sglang.git"
```

### Launch Server (BF16)

```bash
SGLANG_ENABLE_SPEC_V2=1
sglang serve \
  --model-path stepfun-ai/Step-3.5-Flash \
  --served-model-name step3p5-flash \
  --tp-size 8 \
  --tool-call-parser step3p5 \
  --reasoning-parser step3p5 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --enable-multi-layer-eagle \
  --host 0.0.0.0 \
  --port 8000
```

### Launch Server (FP8)

```bash
SGLANG_ENABLE_SPEC_V2=1
sglang serve \
  --model-path stepfun-ai/Step-3.5-Flash-FP8 \
  --served-model-name step3p5-flash \
  --tp-size 8 \
  --ep-size 8 \
  --tool-call-parser step3p5 \
  --reasoning-parser step3p5 \
  --speculative-algorithm EAGLE \
  --speculative-num-steps 3 \
  --speculative-eagle-topk 1 \
  --speculative-num-draft-tokens 4 \
  --enable-multi-layer-eagle \
  --host 0.0.0.0 \
  --port 8000
```

## Testing Your Server

Once running, both vLLM and SGLang expose an OpenAI-compatible API:

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "step3p5-flash",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

Or with Python:

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")
resp = client.chat.completions.create(
    model="step3p5-flash",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(resp.choices[0].message.content)
```

## Transformers (Debug / Verification Only)

For quick testing without a server. Not recommended for production.

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_PATH = "stepfun-ai/Step-3.5-Flash"

tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_PATH,
    trust_remote_code=True,
    torch_dtype="auto",
    device_map="auto",
)

messages = [{"role": "user", "content": "Explain the significance of the number 42."}]
inputs = tokenizer.apply_chat_template(
    messages,
    tokenize=True,
    add_generation_prompt=True,
    return_dict=True,
    return_tensors="pt",
).to(model.device)

generated_ids = model.generate(**inputs, max_new_tokens=128, do_sample=False)
output_text = tokenizer.decode(
    generated_ids[0][inputs.input_ids.shape[1]:],
    skip_special_tokens=True,
)
print(output_text)
```

## Links

- [vLLM Step 3.5 Recipe](https://github.com/vllm-project/recipes/blob/main/StepFun/Step-3.5-Flash.md)
- [vLLM Documentation](https://docs.vllm.ai)
- [SGLang GitHub](https://github.com/sgl-project/sglang)
- [Model Overview](../models/step-3.5-flash.md)
