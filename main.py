from fastapi import FastAPI, Response
from pathlib import Path
from core.orchestrator import run_pipeline
from retrieval.search import search
from memory.store import save_memory, get_memory
from utils.logger import log_event
from utils.cache import get_cache, set_cache

app = FastAPI()
PROMPTS_DIR = Path(__file__).resolve().parent / "prompts"

def normalize_query(query):
    return query.strip().lower()

@app.post("/query")
def query_api(query: str, user_id: str = "default", response: Response = None):

    cache_key = normalize_query(query)

    # 🔥 Redis cache check
    cached = get_cache(cache_key)
    if cached:
        if response is not None:
            response.headers["X-Cache"] = "HIT"
        return {
            **cached,
            "cache_hit": True
        }
    
    docs = search(query)
    memory = get_memory(user_id)

    context = "\n".join(docs) + f"\nUser Memory: {memory}"

    prompts = {
        "generator": open("prompts/generator.txt").read(),
        "critic": open("prompts/critic.txt").read(),
        "optimizer": open("prompts/optimizer.txt").read(),
    }

    result = run_pipeline(query, context, prompts)

    # Example memory extraction (simple rule)
    if "budget" in query.lower():
        save_memory(user_id, "preference", "budget")

    log_event({
    "query": query,
    "response": result["final_answer"],
    "iterations": result["iterations"]
    })

    # Cache the computed response for future identical queries.
    set_cache(cache_key, result)

    if response is not None:
        response.headers["X-Cache"] = "MISS"

    return {
        **result,
        "cache_hit": False
    }