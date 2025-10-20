# MultiAgent Hallucination Guard

> Answer → Retrieve → Verify → **Causal Explain** (mini agentic pipeline)

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](#)
![status](https://img.shields.io/badge/status-ready-blue)
![last-updated](https://img.shields.io/badge/updated-2025-10-20-informational)

```
                    ┌──────────┐
  Question ───────▶ │ Answerer │ ───┐
                    └──────────┘    │
                                    ▼
                               ┌──────────┐
                               │Retriever │ (Wikipedia)
                               └──────────┘
                                    │
                                    ▼
                               ┌──────────┐
                               │ Verifier │ → Score 0..100
                               └──────────┘
                                    │
                                    ▼
                               ┌───────────────┐
                               │ Causal Explain│
                               └───────────────┘
```

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # add your key (optional)
python main.py "Who created BERT and when was it released?"
```

## Makefile
- `make setup` → create venv + install deps
- `make run`   → example run
- `make fmt`   → placeholder (add black/ruff if you like)

---

**Detailed code walkthrough:** see `docs/EXPLANATION.md`.