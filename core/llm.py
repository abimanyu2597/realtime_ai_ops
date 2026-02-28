# core/llm.py
import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env (project root)
load_dotenv()

def _provider() -> str:
    return os.getenv("LLM_PROVIDER", "groq").strip().lower()

def llm_chat(system: str, user: str, temperature: float = 0.2, max_tokens: int = 512) -> str:
    provider = _provider()
    if provider == "openai":
        return _openai_chat(system, user, temperature, max_tokens)
    return _groq_chat(system, user, temperature, max_tokens)

def _groq_chat(system: str, user: str, temperature: float, max_tokens: int) -> str:
    key = os.getenv("GROQ_API_KEY", "").strip()
    if not key:
        return "Missing GROQ_API_KEY. Put it in .env (project root) and restart Streamlit."

    model = os.getenv("GROQ_MODEL", "llama-3.1-70b-versatile").strip()
    url = "https://api.groq.com/openai/v1/chat/completions"

    payload = {
        "model": model,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    }

    try:
        r = requests.post(
            url,
            headers={"Authorization": f"Bearer {key}"},
            json=payload,
            timeout=25,
        )
    except requests.RequestException as e:
        return f"Groq request failed: {e}"

    if r.status_code != 200:
        # Keep it short (avoid dumping too much)
        return f"Groq API error: {r.status_code} {r.text[:300]}"

    try:
        return r.json()["choices"][0]["message"]["content"].strip()
    except Exception:
        return "Groq API returned an unexpected response format."

def _openai_chat(system: str, user: str, temperature: float, max_tokens: int) -> str:
    # Optional: only if you add OPENAI_API_KEY and want paid OpenAI usage.
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key:
        return "Missing OPENAI_API_KEY. Add it to .env and set LLM_PROVIDER=openai"

    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini").strip()
    url = "https://api.openai.com/v1/chat/completions"

    payload = {
        "model": model,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    }

    try:
        r = requests.post(
            url,
            headers={"Authorization": f"Bearer {key}"},
            json=payload,
            timeout=25,
        )
    except requests.RequestException as e:
        return f"OpenAI request failed: {e}"

    if r.status_code != 200:
        return f"OpenAI API error: {r.status_code} {r.text[:300]}"

    try:
        return r.json()["choices"][0]["message"]["content"].strip()
    except Exception:
        return "OpenAI API returned an unexpected response format."