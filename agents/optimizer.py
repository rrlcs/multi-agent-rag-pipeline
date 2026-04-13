from core.llm import call_llm


def optimize(answer, critique, prompt_template):
    prompt = prompt_template.format(answer=answer, critique=critique)
    return call_llm(prompt)
from core.llm import call_llm

def optimize(answer, critique, prompt_template):
    prompt = prompt_template.format(answer=answer, critique=critique)
    return call_llm(prompt)