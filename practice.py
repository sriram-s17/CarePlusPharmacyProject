def build_prompt(role, task, context, data, output_format, limits):
    prompt = f"""ROLE
{role}

TASK
{task}

CONTEXT
{context}

DATA
{data}

FORMAT
{output_format}

LIMITS
{limits}"""

    return prompt

prompt = build_prompt(
    role="You are a pharmacy analyst.",
    task="Analyse customer complaints.",
    context="These are CarePlus customer reviews.",
    data="Medicine unavailable. Long billing queue.",
    output_format="Give bullet points.",
    limits="Use only the given reviews."
)

print(prompt)