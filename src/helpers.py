import os
import time
from dotenv import load_dotenv
from openai import OpenAI

if __name__ != "__main__":
    load_dotenv()
else:
    load_dotenv()

_client = None
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4.1-mini")

def _get_client():
    global _client
    if _client is None:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY not found. Add it to your .env file or set it in your shell before calling call_openai()."
            )
        _client = OpenAI(api_key=api_key)
    return _client

def call_openai(prompt, model=MODEL_NAME, temperature=0.7, max_tokens=300, seed=None, response_format=None):
    params = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": temperature,
        "max_tokens": max_tokens,
    }
    if seed is not None:
        params["seed"] = seed
    if response_format is not None:
        params["response_format"] = response_format
    response = _get_client().chat.completions.create(**params)
    return response.choices[0].message.content.strip()

def run_prompt_n_times(prompt, n, delay=1.0, **kwargs):
    rows = []
    for i in range(n):
        try:
            output = call_openai(prompt, **kwargs)
            rows.append({"run": i + 1, "status": "ok", "output": output})
        except Exception as exc:
            rows.append({"run": i + 1, "status": "error", "output": str(exc)})
        time.sleep(delay)
    return rows
