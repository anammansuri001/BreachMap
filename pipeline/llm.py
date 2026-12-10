"""Small LLM wrapper. Default: Google Gemini free tier (key from aistudio.google.com).

Every answer is cached in results/llm_cache.jsonl, keyed by provider, model,
prompt and run number, so re-running never spends quota and the demo works offline.
To swap providers, add a branch in _call() and set LLM_PROVIDER.
"""
import hashlib
import json
import os
import time

from dotenv import load_dotenv

from .common import RESULTS

load_dotenv()
CACHE = RESULTS / "llm_cache.jsonl"
_cache = None


def _load_cache():
    global _cache
    if _cache is None:
        _cache = {}
        if CACHE.exists():
            for line in CACHE.read_text(encoding="utf-8").splitlines():
                d = json.loads(line)
                _cache[d["key"]] = d["text"]
    return _cache


def provider_model():
    provider = os.getenv("LLM_PROVIDER", "gemini")
    model = os.getenv("LLM_MODEL") or {"gemini": "gemini-3.5-flash-lite",
                                       "anthropic": "claude-sonnet-5-5",
                                       "openai": "gpt-4o-mini"}[provider]
    return provider, model


def _call(provider, model, system, user):
    if provider == "gemini":
        from google import genai
        from google.genai import types
        client = genai.Client()  # reads GEMINI_API_KEY
        r = client.models.generate_content(
            model=model, contents=user,
            config=types.GenerateContentConfig(system_instruction=system, temperature=0,
                                               response_mime_type="application/json"))
        return r.text
    if provider == "anthropic":
        import anthropic
        m = anthropic.Anthropic().messages.create(model=model, max_tokens=300, system=system,
                                                  messages=[{"role": "user", "content": user}])
        return m.content[0].text
    if provider == "openai":
        from openai import OpenAI
        r = OpenAI().chat.completions.create(model=model, messages=[
            {"role": "system", "content": system}, {"role": "user", "content": user}])
        return r.choices[0].message.content
    raise ValueError(f"Unknown LLM_PROVIDER {provider}")


def ask(system: str, user: str, run: int = 1, retries: int = 5, pause: float = 4.0) -> str:
    """Return the model's text, from cache if seen before. `pause` keeps us under free-tier RPM."""
    provider, model = provider_model()
    key = hashlib.sha256(json.dumps([provider, model, system, user, run]).encode()).hexdigest()
    cache = _load_cache()
    if key in cache:
        return cache[key]
    for attempt in range(retries):
        try:
            text = _call(provider, model, system, user)
            break
        except Exception as e:  # rate limit or transient error: back off
            if "per day" in str(e) or "PerDay" in str(e):
                raise RuntimeError("Daily free-tier quota used up. Re-run tomorrow; finished pairs are cached.") from e
            wait = pause * (2 ** attempt)
            print(f"  LLM error ({e.__class__.__name__}): retrying in {wait:.0f}s")
            time.sleep(wait)
    else:
        raise RuntimeError("LLM failed after retries")
    RESULTS.mkdir(exist_ok=True)
    with CACHE.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"key": key, "provider": provider, "model": model, "run": run,
                            "text": text}) + "\n")
    cache[key] = text
    time.sleep(pause)
    return text
