# SupportFlow — Enterprise Agent for Customer Support Automation

SupportFlow is a multi-agent customer support system prototype built for the Kaggle × Google Capstone project.
It demonstrates triage, reply drafting, escalation, session memory, observability, and evaluation.

## Features
- Ingest CSV tickets and run pipeline
- Triage classifier (sklearn) + LLM-based response generator
- Orchestrator agent that routes tickets to Triage, Response, Analyst
- Simple Memory Bank (JSON) for long-term customer info
- Logging & metrics (CSV) for observability
- Evaluation scripts for triage and response

## Quick start (local or Kaggle)
1. Install dependencies:
   `pip install -r requirements.txt`
2. Place dataset CSV at `data/supportflow_synthetic.csv` (already provided).
3. Export LLM key if using OpenAI:
   `export OPENAI_API_KEY="sk-..."`
   (or configure your LLM wrapper in `agents/llm_client.py`)
4. Run end-to-end demo:
   `python main.py --mode demo --input data/supportflow_synthetic.csv --limit 200`

## Files
- `main.py` — entrypoint / demo runner
- `agents/` — orchestrator, triage, response agent code
- `tools/` — mock API tools (ticket API, email sender)
- `memory/` — Memory Bank implementation
- `evaluations/` — evaluation and metrics scripts
- `notebooks/` — Kaggle-ready notebook (optional)

## License
This project is original (created for the course). Use freely, but retain author credit when publishing.
