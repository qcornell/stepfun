# Training with SteptronOSS

> StepFun's open-source training framework for SFT, RLVR, and evaluation workflows.

## What Is SteptronOSS?

SteptronOSS is the official open-source training framework used to train Step 3.5 Flash. It supports:

- **SFT** (Supervised Fine-Tuning)
- **RLVR** (Reinforcement Learning with Verifiable Rewards)
- **Evaluation** pipelines

It's Apache 2.0 licensed and publicly available.

## Repository

- **GitHub:** [stepfun-ai/SteptronOSS](https://github.com/stepfun-ai/SteptronOSS)
- **License:** Apache 2.0

## Relationship to Step 3.5 Flash

The Step 3.5 Flash Base model card references SteptronOSS as the recommended framework for:

1. Fine-tuning with the [Step-3.5-Flash-SFT dataset](../datasets/step-3.5-flash-sft.md)
2. Building custom RL training pipelines
3. Running evaluation workflows

## What's Public vs. Private

| Component | Status |
|---|---|
| SteptronOSS framework | ✅ Public (Apache 2.0) |
| SFT dataset | ✅ Public (dual-licensed — see [dataset page](../datasets/step-3.5-flash-sft.md)) |
| Full pretraining data | ❌ Not public |
| Internal RL pipelines | ❌ Not public (scalable RL is described in the tech report but code is internal) |
| Internal evaluation harnesses | ❌ Not public |

## Getting Started

```bash
git clone https://github.com/stepfun-ai/SteptronOSS.git
cd SteptronOSS
# Follow the README for setup instructions
```

## Links

- [SteptronOSS GitHub](https://github.com/stepfun-ai/SteptronOSS)
- [SFT Dataset](../datasets/step-3.5-flash-sft.md)
- [Step 3.5 Flash Base Model](https://huggingface.co/stepfun-ai/Step-3.5-Flash-Base)
- [Technical Report](https://arxiv.org/abs/2602.10604)
