#!/usr/bin/env python3
"""
Download model cards and config files from HuggingFace.

Fetches only lightweight metadata (README, configs) — not model weights.
Useful for keeping documentation in sync with upstream.

Usage:
    python scripts/download_model_cards.py
"""

import os
import sys

def main():
    try:
        from huggingface_hub import snapshot_download
    except ImportError:
        print("Error: huggingface_hub not installed.")
        print("Install it with: pip install -U huggingface_hub")
        sys.exit(1)

    repos = [
        {
            "repo_id": "stepfun-ai/Step-3.5-Flash",
            "out": "sources/hf/Step-3.5-Flash",
            "patterns": ["README.md", "config.json", "generation_config.json", ".gitattributes"],
        },
        {
            "repo_id": "stepfun-ai/Step-3.5-Flash-Base",
            "out": "sources/hf/Step-3.5-Flash-Base",
            "patterns": ["README.md", "config.json"],
        },
        {
            "repo_id": "stepfun-ai/Step-3.5-Flash-FP8",
            "out": "sources/hf/Step-3.5-Flash-FP8",
            "patterns": ["README.md", "config.json"],
        },
    ]

    dataset_repos = [
        {
            "repo_id": "stepfun-ai/Step-3.5-Flash-SFT",
            "out": "sources/hf_datasets/Step-3.5-Flash-SFT",
            "patterns": ["README.md"],
        },
    ]

    for repo in repos:
        out = os.path.abspath(repo["out"])
        os.makedirs(out, exist_ok=True)
        print(f"Fetching {repo['repo_id']} → {out}")
        snapshot_download(
            repo_id=repo["repo_id"],
            repo_type="model",
            local_dir=out,
            local_dir_use_symlinks=False,
            allow_patterns=repo["patterns"],
        )

    for repo in dataset_repos:
        out = os.path.abspath(repo["out"])
        os.makedirs(out, exist_ok=True)
        print(f"Fetching {repo['repo_id']} → {out}")
        snapshot_download(
            repo_id=repo["repo_id"],
            repo_type="dataset",
            local_dir=out,
            local_dir_use_symlinks=False,
            allow_patterns=repo["patterns"],
        )

    print("\nDone! Model cards saved to sources/hf/")


if __name__ == "__main__":
    main()
