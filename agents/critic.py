import json
from core.llm import call_llm

def critique(answer, prompt_template):
    prompt = prompt_template.format(answer=answer)
    response = call_llm(prompt)

    try:
        return json.loads(response)
    except:
        return {
            "score": 0.5,
            "issues": ["parsing failed"],
            "suggestions": ["retry"]
        }