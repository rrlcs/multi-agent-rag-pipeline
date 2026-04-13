import json
import sys
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from core.orchestrator import run_pipeline
from core.baseline import run_baseline
from retrieval.search import search

def simple_score(answer, expected):
    return 1 if expected.lower() in answer.lower() else 0

def evaluate():

    dataset = json.loads((PROJECT_ROOT / "eval" / "dataset.json").read_text())

    prompts = {
        "generator": (PROJECT_ROOT / "prompts" / "generator.txt").read_text(),
        "critic": (PROJECT_ROOT / "prompts" / "critic.txt").read_text(),
        "optimizer": (PROJECT_ROOT / "prompts" / "optimizer.txt").read_text(),
        "quick_critic": (PROJECT_ROOT / "prompts" / "quick_critic.txt").read_text(),
    }

    results = []

    for item in dataset:
        query = item["query"]
        expected = item["expected"]

        docs = search(query)
        context = "\n".join(docs)

        # Baseline
        t1 = time.time()
        base_answer = run_baseline(query, context, prompts)
        base_time = time.time() - t1

        # Multi-agent
        t2 = time.time()
        agent_result = run_pipeline(query, context, prompts)
        agent_time = time.time() - t2

        agent_answer = agent_result["final_answer"]

        results.append({
            "query": query,
            "baseline_score": simple_score(base_answer, expected),
            "agent_score": simple_score(agent_answer, expected),
            "baseline_time": base_time,
            "agent_time": agent_time
        })

    print(json.dumps(results, indent=2))
    
    avg_baseline = sum(r["baseline_score"] for r in results) / len(results)
    avg_agent = sum(r["agent_score"] for r in results) / len(results)

    print("\nSummary:")
    print("Baseline Score:", avg_baseline)
    print("Agent Score:", avg_agent)


if __name__ == "__main__":
    evaluate()