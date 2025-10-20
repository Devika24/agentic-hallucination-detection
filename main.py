import os, json, wikipedia
from typing import List, Tuple, Dict, Any
from dotenv import load_dotenv
from rapidfuzz import fuzz

# Optional OpenAI client
OPENAI_AVAILABLE = True
try:
    from openai import OpenAI
except Exception:
    OPENAI_AVAILABLE = False

load_dotenv()
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
api_key = os.getenv("OPENAI_API_KEY")
client = None
if OPENAI_AVAILABLE and api_key:
    client = OpenAI(api_key=api_key)

def answer_with_llm(question: str) -> str:
    if client is None:
        return f"[Placeholder answer] {question}"
    resp = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[{"role":"system","content":"You are a concise expert."},
                  {"role":"user","content":question}]
    )
    return resp.choices[0].message.content.strip()

def retrieve_wikipedia(question: str, k: int = 4) -> List[Tuple[str, str]]:
    titles = wikipedia.search(question)[:k]
    out = []
    for t in titles:
        try:
            s = wikipedia.summary(t, sentences=5)
            out.append((t, s))
        except Exception:
            continue
    return out

def factuality_score(answer: str, snippets: List[Tuple[str,str]]) -> int:
    best = 0
    for _, s in snippets:
        best = max(best, fuzz.token_set_ratio(answer, s))
    return int(best)

def causal_explainer(question: str, answer: str, evidence_titles: List[str]) -> str:
    prompt = (
        "You are a reliability analyst. Given the QUESTION, LLM ANSWER, and EVIDENCE TITLES, "
        "explain in 4-6 bullets where hallucinations might occur and concrete steps to mitigate.\n\n"
        f"QUESTION: {question}\n\nANSWER: {answer}\n\nEVIDENCE: {evidence_titles}\n"
    )
    if client is None:
        return ("- Evidence coverage may be incomplete.\n"
                "- Ambiguous entities could cause date/name errors.\n"
                "- Mitigate by grounding with citations and verifying dates across 2+ sources.\n"
                "- Prefer direct quotes for proper nouns; avoid extrapolation.\n"
                "- If confidence <70, state uncertainty and request clarification.")
    r = client.chat.completions.create(
        model=OPENAI_MODEL, messages=[{"role":"user","content":prompt}]
    )
    return r.choices[0].message.content.strip()

def run(question: str) -> Dict[str, Any]:
    ans = answer_with_llm(question)
    ev = retrieve_wikipedia(question, k=6)
    score = factuality_score(ans, ev)
    titles = [t for t,_ in ev]
    caus = causal_explainer(question, ans, titles)
    return {
        "question": question,
        "answer": ans,
        "evidence_titles": titles,
        "factuality_score_0_to_100": score,
        "causal_analysis": caus
    }

if __name__ == "__main__":
    import sys
    q = " ".join(sys.argv[1:]).strip() or "What is transfer learning in NLP? Give a classic example."
    result = run(q)
    print(json.dumps(result, indent=2, ensure_ascii=False))