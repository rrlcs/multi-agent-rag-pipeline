from agents.generator import generate
from agents.critic import critique
from agents.optimizer import optimize

def is_high_confidence(query, context, answer):
    if len(answer.split()) < 5:
        return False

    context_words = set(context.lower().split())
    answer_words = set(answer.lower().split())

    overlap = len(context_words & answer_words)

    if overlap < 3:
        return False

    keywords = ["november", "february", "winter", "budget"]
    if any(k in answer.lower() for k in keywords):
        return True

    return False


def run_pipeline(query, context, prompts):

    # 1️⃣ Single LLM call
    answer = generate(query, context, prompts["generator"])

    # 🔥 Cheap gating (NO LLM CALL)
    if is_high_confidence(query, context, answer):
        return {
            "final_answer": answer,
            "mode": "fast-path",
            "iterations": []
        }

    # 🔥 Only now use multi-agent (rare)
    feedback = critique(answer, prompts["critic"])

    if feedback["score"] < 0.8:
        improved = optimize(answer, feedback, prompts["optimizer"])
        return {
            "final_answer": improved,
            "mode": "refined",
            "iterations": [feedback]
        }

    return {
        "final_answer": answer,
        "mode": "accepted",
        "iterations": []
    }