# agents/llm_client.py
import os
try:
    import openai
except Exception:
    openai = None
OPENAI_KEY = os.getenv("OPENAI_API_KEY")
if OPENAI_KEY and openai:
    openai.api_key = OPENAI_KEY

def call_llm(prompt, model="gpt-4o-mini", max_tokens=300, temperature=0.2):
    """Minimal wrapper — swap provider or implement streaming if needed."""
    if not (OPENAI_KEY and openai):
        # fallback: deterministic placeholder for offline demo
        return '{"reply": "LLM_KEY_NOT_SET — placeholder response.", "explanation": "No API key provided.", "confidence": 0.4}'
    resp = openai.ChatCompletion.create(
        model=model,
        messages=[{"role":"user","content":prompt}],
        max_tokens=max_tokens,
        temperature=temperature
    )
    return resp.choices[0].message.content.strip()
