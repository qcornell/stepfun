#!/usr/bin/env python3
"""
Download Step 3.5 Flash GGUF weights from HuggingFace.

Downloads the Q4_K_S quantized model (~111.5 GB total across 12 shards).
Requires: pip install huggingface_hub

Usage:
    python scripts/download_gguf.py
    python scripts/download_gguf.py --out ./my-models
"""

import argparse
import os
import sys

def main():
    parser = argparse.ArgumentParser(
        description="Download Step 3.5 Flash GGUF Q4_K_S weights"
    )
    parser.add_argument(
        "--out",
        default="./models",
        help="Output directory (default: ./models)",
    )
    parser.add_argument(
        "--repo-id",
        default="stepfun-ai/Step-3.5-Flash-GGUF-Q4_K_S",
        help="HuggingFace repo ID",
    )
    args = parser.parse_args()

    try:
        from huggingface_hub import snapshot_download
    except ImportError:
        print("Error: huggingface_hub not installed.")
        print("Install it with: pip install -U huggingface_hub")
        sys.exit(1)

    out_dir = os.path.abspath(args.out)
    os.makedirs(out_dir, exist_ok=True)

    print(f"Downloading {args.repo_id} to {out_dir}")
    print("This will download ~111.5 GB. Make sure you have enough disk space.")
    print("=" * 60)

    snapshot_download(
        repo_id=args.repo_id,
        repo_type="model",
        local_dir=out_dir,
        local_dir_use_symlinks=False,
        # Only download GGUF files and metadata (skip any non-essential files)
        allow_patterns=["*.gguf", "*.json", "README.md", ".gitattributes"],
    )

    print("=" * 60)
    print(f"Download complete! Weights saved to: {out_dir}")
    print()
    print("Run inference with:")
    print(f"  ./llama.cpp/build/bin/llama-cli -m {out_dir}/step3.5_flash_Q4_K_S.gguf \\")
    print("    -c 16384 -b 2048 -ub 2048 -fa on --temp 0.6 -p 'Hello!'")


if __name__ == "__main__":
    main()
