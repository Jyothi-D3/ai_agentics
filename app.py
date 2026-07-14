import os
import time
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

MODELS = {
    "NVIDIA Nemotron Nano 30B":  "nvidia/nemotron-3-nano-30b-a3b:free",
    "Google Gemma 4 26B":          "google/gemma-4-26b-a4b-it:free",
    "Cohere North Mini":          "cohere/north-mini-code:free",
    "OpenAI GPT OSS 20B":         "openai/gpt-oss-20b:free",
}

st.set_page_config(page_title="AI Model Comparison", layout="wide")

st.title("🤖 Multi-Model AI Comparison")
st.caption("Compare responses from 4 free AI models side by side — powered by OpenRouter")

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Settings")

    selected = st.multiselect(
        "Models to compare",
        options=list(MODELS.keys()),
        default=list(MODELS.keys()),
    )

    timeout_val = st.slider("Request timeout (s)", 10, 60, 30)

    st.divider()
    st.markdown("**Models are free via [OpenRouter](https://openrouter.ai)**")

# ── Input ─────────────────────────────────────────────────────────────────────
question = st.text_area(
    "Your question",
    placeholder="Ask anything — e.g. Explain quantum entanglement simply.",
    height=120,
)

run = st.button("🚀 Compare", type="primary", disabled=not question.strip())

# ── Helper ────────────────────────────────────────────────────────────────────
def query_model(model_id: str, prompt: str, timeout: int) -> dict:
    start = time.time()
    try:
        resp = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": model_id,
                "messages": [{"role": "user", "content": prompt}],
            },
            timeout=timeout,
        )
        elapsed = time.time() - start
        resp.raise_for_status()
        data = resp.json()
        choices = data.get("choices") or []
        if not choices:
            return {"error": "Empty response from model (no choices returned)", "elapsed": elapsed}
        msg = choices[0].get("message", {})
        text = msg.get("content") or ""
        reasoning = msg.get("reasoning") or ""
        usage = data.get("usage", {})
        return {
            "text": text,
            "reasoning": reasoning,
            "elapsed": elapsed,
            "prompt_tokens": usage.get("prompt_tokens", 0),
            "completion_tokens": usage.get("completion_tokens", 0),
        }
    except requests.exceptions.Timeout:
        return {"error": f"Timed out after {timeout}s", "elapsed": time.time() - start}
    except requests.exceptions.HTTPError as e:
        body = resp.json() if resp.content else {}
        msg = body.get("error", {}).get("message") or str(e)
        return {"error": f"HTTP {resp.status_code}: {msg}", "elapsed": time.time() - start}
    except Exception as e:
        return {"error": str(e), "elapsed": time.time() - start}

# ── Results ───────────────────────────────────────────────────────────────────
if run and question.strip():
    if not selected:
        st.warning("Select at least one model in the sidebar.")
        st.stop()

    if not API_KEY:
        st.error("OPENROUTER_API_KEY not found. Add it to your .env file.")
        st.stop()

    cols = st.columns(len(selected))
    results = {}

    for col, name in zip(cols, selected):
        model_id = MODELS[name]
        with col:
            with st.spinner(f"Querying {name}…"):
                result = query_model(model_id, question, timeout_val)
            results[name] = result

            if "error" in result:
                st.error(f"**{name}**\n\n{result['error']}")
                st.metric("Time", f"{result['elapsed']:.2f}s")
            else:
                st.subheader(name)
                m1, m2, m3 = st.columns(3)
                m1.metric("⏱ Latency", f"{result['elapsed']:.2f}s")
                m2.metric("📤 Prompt tokens", result["prompt_tokens"])
                m3.metric("📥 Response tokens", result["completion_tokens"])
                st.markdown(result["text"])
                if result.get("reasoning"):
                    with st.expander("🧠 Model reasoning"):
                        st.caption(result["reasoning"])

    # ── Summary bar ──────────────────────────────────────────────────────────
    succeeded = [n for n, r in results.items() if "error" not in r]
    st.divider()
    if succeeded:
        fastest = min(succeeded, key=lambda n: results[n]["elapsed"])
        most_tokens = max(succeeded, key=lambda n: results[n]["completion_tokens"])
        c1, c2, c3 = st.columns(3)
        c1.success(f"✅ {len(succeeded)}/{len(selected)} models succeeded")
        c2.info(f"⚡ Fastest: **{fastest}** ({results[fastest]['elapsed']:.2f}s)")
        c3.info(f"📝 Most detailed: **{most_tokens}** ({results[most_tokens]['completion_tokens']} tokens)")
    else:
        st.error("All models failed. Check your API key or try again.")
