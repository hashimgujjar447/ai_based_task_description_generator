import httpx
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPEN_ROUTER_API")
BASE_URL = "https://openrouter.ai/api/v1/chat/completions"

MODELS = [
    "openai/gpt-oss-120b:free",
    "openai/gpt-oss-20b:free",
    "meta-llama/llama-3.3-70b-instruct:free",
    "qwen/qwen3-next-80b-a3b-instruct:free",
    "google/gemma-4-31b-it:free",
    "google/gemma-4-26b-a4b-it:free"
]

DEFAULT_MODEL = "openai/gpt-oss-120b:free"

async def chat(messages: list, model: str = DEFAULT_MODEL) -> dict:
    if not API_KEY:
        raise ValueError("OPEN_ROUTER_API key not found in .env file")

    payload = {
        "model": model,
        "messages": messages,
        "reasoning": {"enabled": True},
    }

    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.post(
            url=BASE_URL,
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
            },
            json=payload
        )

        response.raise_for_status()
        return response.json()


def get_reply(response: dict) -> str:
    try:
        return response["choices"][0]["message"]["content"]
    except (KeyError, IndexError):
        return "Error: Could not parse response"