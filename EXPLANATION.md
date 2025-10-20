# Code Explanation — Agentic hallucination detection

## Files
- `main.py` — pipeline orchestration & functions
- `requirements.txt`, `.env.example`, `Makefile`

## Functions
- `answer_with_llm(q)`: uses OpenAI chat (or placeholder).
- `retrieve_wikipedia(q, k)`: search + 5-sentence summaries.
- `factuality_score(answer, snippets)`: RapidFuzz token-set ratio (max over snippets).
- `causal_explainer(...)`: bullet mitigation tips (OpenAI or static template).
- `run(question)`: ties it all together and returns a JSON dict.

## Output
A JSON object printed to stdout with: question, answer, evidence_titles, factuality_score_0_to_100, causal_analysis.

## Notes
- Works without API key (reduced functionality).
- Swap Wikipedia for your own retrieval backends.
