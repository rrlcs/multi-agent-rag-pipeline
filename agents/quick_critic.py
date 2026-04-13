import json
from core.llm import call_llm

def quick_critique(answer, prompt_template):
    prompt = prompt_template.replace("{answer}", answer)
    response = call_llm(prompt, temperature=0)

    try:
        return json.loads(response)
    except:
        return {"score": 0.5}