import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
if not API_KEY:
    raise ValueError("OPENROUTER_API_KEY not found in .env")

PROMPT = "What is the capital of France? Answer in one sentence."

# Pricing per 1M tokens (input, output) in USD — from openrouter.ai/models
PRICING = {
    "openai/gpt-3.5-turbo":           (0.50,  1.50),
    "openai/gpt-4o-mini":             (0.15,  0.60),
    "anthropic/claude-3-haiku":       (0.25,  1.25),
    "meta-llama/llama-3.1-8b-instruct": (0.055, 0.055),
}

MODELS = list(PRICING.keys())


def query_model(model):
    start = time.time()
    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": model,
                "messages": [{"role": "user", "content": PROMPT}],
            },
            timeout=30,
        )
        elapsed = time.time() - start
        response.raise_for_status()
    except requests.exceptions.Timeout:
        return {"error": "Request timed out after 30s", "elapsed": time.time() - start}
    except requests.exceptions.ConnectionError:
        return {"error": "Network connection failed", "elapsed": time.time() - start}
    except requests.exceptions.HTTPError as e:
        body = response.json() if response.content else {}
        msg = body.get("error", {}).get("message") or str(e)
        return {"error": f"HTTP {response.status_code}: {msg}", "elapsed": elapsed}
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {e}", "elapsed": time.time() - start}

    try:
        data = response.json()
        text = data["choices"][0]["message"]["content"]
    except (ValueError, KeyError, IndexError) as e:
        return {"error": f"Unexpected response format: {e}", "elapsed": elapsed}

    usage = data.get("usage", {})
    prompt_tokens = usage.get("prompt_tokens", 0)
    completion_tokens = usage.get("completion_tokens", 0)
    input_rate, output_rate = PRICING[model]
    cost = (prompt_tokens * input_rate + completion_tokens * output_rate) / 1_000_000

    return {
        "text": text,
        "elapsed": elapsed,
        "prompt_tokens": prompt_tokens,
        "completion_tokens": completion_tokens,
        "cost": cost,
    }


WIDTH = 64
succeeded, failed = 0, 0

for model in MODELS:
    result = query_model(model)
    print(f"\n{'='*WIDTH}")
    print(f"  Model   : {model}")
    print(f"{'='*WIDTH}")

    if "error" in result:
        print(f"  [FAILED] {result['error']}")
        print(f"  Time    : {result['elapsed']:.2f}s")
        failed += 1
    else:
        print(f"  Response: {result['text']}")
        print(f"  Time    : {result['elapsed']:.2f}s")
        print(f"  Tokens  : {result['prompt_tokens']} in / {result['completion_tokens']} out")
        print(f"  Cost    : ${result['cost']:.6f}")
        succeeded += 1

print(f"\n{'='*WIDTH}")
print(f"  Summary : {succeeded} succeeded, {failed} failed out of {len(MODELS)} models")
print(f"{'='*WIDTH}\n")
