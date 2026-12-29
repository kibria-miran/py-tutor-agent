"""Check that a NIM model supports tool calling: python connectivity_test.py [model_id]"""
import sys

from openai import OpenAI

import config

TOOLS = [{
    "type": "function",
    "function": {
        "name": "add",
        "description": "Add two integers.",
        "parameters": {
            "type": "object",
            "properties": {"a": {"type": "integer"}, "b": {"type": "integer"}},
            "required": ["a", "b"],
        },
    },
}]


def main() -> int:
    model = sys.argv[1] if len(sys.argv) > 1 else config.MODEL_ID
    if not config.NVIDIA_API_KEY or not model:
        print("Set NVIDIA_API_KEY and MODEL_ID in .env, or pass a model ID.")
        return 1
    client = OpenAI(
        base_url=config.API_BASE, api_key=config.NVIDIA_API_KEY, timeout=config.API_TIMEOUT
    )
    reply = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": "Use the add tool for 2 and 3."}],
        tools=TOOLS,
        tool_choice="auto",
    )
    message = reply.choices[0].message
    print("TOOL CALLS:", message.tool_calls)
    print("TEXT:", message.content)
    return 0 if message.tool_calls else 1


if __name__ == "__main__":
    raise SystemExit(main())
