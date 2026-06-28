import os

import requests
from dotenv import load_dotenv

from memory import load_memory, save_memory
from prompts import SYSTEM_PROMPT
from tools import get_joke

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = "poolside/laguna-m.1:free"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


def call_llm(messages):
    if not OPENROUTER_API_KEY:
        return {
            "error": "missing_api_key",
            "message": "OPENROUTER_API_KEY is not configured",
        }

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": MODEL,
        "messages": messages,
    }

    try:
        response = requests.post(
            OPENROUTER_URL,
            headers=headers,
            json=payload,
            timeout=30,
        )

        if response.status_code == 429:
            return {"error": "rate_limit", "message": "Rate limit exceeded"}

        if response.status_code != 200:
            return {"error": "api_error", "message": response.text}

        return response.json()
    except requests.exceptions.RequestException as exc:
        return {"error": "network_error", "message": str(exc)}


def agent_loop(user_input):
    memory = load_memory()
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.extend(memory)
    messages.append({"role": "user", "content": user_input})

    result = call_llm(messages)
    if isinstance(result, dict) and "error" in result:
        return get_joke(user_input)

    message = result.get("choices", [{}])[0].get("message", {})
    final_answer = (message.get("content") or "").strip()

    if not final_answer:
        return get_joke(user_input)

    messages.append({"role": "assistant", "content": final_answer})
    save_memory(messages[1:])
    return final_answer


if __name__ == "__main__":
    print("====================================")
    print("        Joke AI Agent")
    print("====================================")
    print("Type 'exit' to stop.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        try:
            answer = agent_loop(user_input)
            print("Agent:", answer)
        except Exception as exc:
            print("Error:", exc)
