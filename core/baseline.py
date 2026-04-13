from agents.generator import generate

def run_baseline(query, context, prompts):
    return generate(query, context, prompts["generator"])