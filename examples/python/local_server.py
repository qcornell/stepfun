"""
Chat with a locally-running Step 3.5 Flash instance.

Works with llama.cpp server, vLLM, or SGLang — anything
exposing an OpenAI-compatible endpoint.

Setup:
    pip install openai
    # Start your local server first (see docs/local/llama-cpp.md)

Usage:
    python examples/python/local_server.py
    python examples/python/local_server.py --url http://localhost:8000/v1
"""

import argparse
from openai import OpenAI

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--url",
        default="http://localhost:8080/v1",
        help="Local server base URL (default: http://localhost:8080/v1)",
    )
    parser.add_argument(
        "--model",
        default="step-3.5-flash",
        help="Model name as served (default: step-3.5-flash)",
    )
    args = parser.parse_args()

    client = OpenAI(base_url=args.url, api_key="not-needed")

    print(f"Connected to {args.url}")
    print("Type your message (Ctrl+C to quit):\n")

    messages = [{"role": "system", "content": "You are a helpful assistant."}]

    while True:
        try:
            user_input = input("You: ").strip()
            if not user_input:
                continue

            messages.append({"role": "user", "content": user_input})

            resp = client.chat.completions.create(
                model=args.model,
                messages=messages,
                temperature=0.6,
                top_p=0.95,
            )

            reply = resp.choices[0].message.content
            messages.append({"role": "assistant", "content": reply})
            print(f"\nStep 3.5: {reply}\n")

        except KeyboardInterrupt:
            print("\nBye!")
            break


if __name__ == "__main__":
    main()
