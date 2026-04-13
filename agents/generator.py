from core.llm import call_llm

def generate(query, context, prompt_template):
    prompt = prompt_template.format(query=query, context=context)
    return call_llm(prompt)