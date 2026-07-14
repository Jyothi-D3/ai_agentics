import os
import time
import requests
from dotenv import load_dotenv
from tabulate import tabulate

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
if not API_KEY:
    raise ValueError("OPENROUTER_API_KEY not found in .env")

PROMPT = "What is the capital of France? Answer in one sentence."

# Free models on OpenRouter (pricing = $0) — from openrouter.ai/models
PRICING = {
    "nvidia/nemotron-3-nano-30b-a3b:free":    (0, 0),
    "google/gemma-4-26b-a4b-it:free":         (0, 0),
    "cohere/north-mini-code:free":            (0, 0),
    "openai/gpt-oss-20b:free":                (0, 0),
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
    cost = (prompt_tokens * input_rate + completion_tokens * output_rate) / 1_000_000 if (input_rate or output_rate) else 0

    return {
        "text": text,
        "elapsed": elapsed,
        "prompt_tokens": prompt_tokens,
        "completion_tokens": completion_tokens,
        "cost": cost,
    }


rows = []
for model in MODELS:
    print(f"Querying {model}...", flush=True)
    result = query_model(model)
    if "error" in result:
        rows.append([model, f"[FAILED] {result['error']}", f"{result['elapsed']:.2f}s", "-", "-"])
    else:
        rows.append([
            model,
            result["text"],
            f"{result['elapsed']:.2f}s",
            f"{result['prompt_tokens']}↑ {result['completion_tokens']}↓",
            "free" if result["cost"] == 0 else f"${result['cost']:.6f}",
        ])

print()
print(tabulate(
    rows,
    headers=["Model", "Response", "Time", "Tokens", "Cost"],
    tablefmt="rounded_outline",
    maxcolwidths=[None, 45, None, None, None],
))
succeeded = sum(1 for r in rows if not r[1].startswith("[FAILED]"))
print(f"\n{succeeded}/{len(MODELS)} models succeeded.")
