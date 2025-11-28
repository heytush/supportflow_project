# agents/response_agent.py
from .llm_client import call_llm
import json

RESPONSE_PROMPT = """
You are a helpful customer support assistant. Given the customer message and triage label, produce:
1) A short personalized reply (2-4 sentences),
2) A short explanation of why this reply fits,
3) A confidence score 0-1.

Customer message:
{message}

Triage label: {label}
Customer id: {customer_id}
Prior agent notes: {notes}
Return a JSON object with keys: reply, explanation, confidence
"""

def generate_reply(message, label, customer_id, notes=""):
    prompt = RESPONSE_PROMPT.format(message=message, label=label, customer_id=customer_id, notes=notes)
    raw = call_llm(prompt)
    # try to parse JSON or simple fallback
    try:
        parsed = json.loads(raw)
        return parsed.get("reply",""), parsed.get("explanation",""), parsed.get("confidence",0.0)
    except Exception:
        # fallback: attempt to extract JSON blob from text
        try:
            # find first '{' and last '}' and load slice
            start = raw.find('{')
            end = raw.rfind('}')
            if start != -1 and end != -1:
                parsed = json.loads(raw[start:end+1])
                return parsed.get("reply",""), parsed.get("explanation",""), parsed.get("confidence",0.0)
        except Exception:
            pass
        return raw, "Could not parse structured output from model.", 0.35
