
from openai import OpenAI

OLLAMA_BASE_URL = "http://localhost:11434/v1"
OLLAMA_MODEL = "qwen2.5:3b"


def get_ollama_client():
    return OpenAI(
        base_url=OLLAMA_BASE_URL,
        api_key="ollama"
    )


def ask_ollama(prompt: str, system_prompt: str = "You are a helpful AI assistant.") -> str:
    client = get_ollama_client()

    response = client.chat.completions.create(
        model=OLLAMA_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        temperature=0.4
    )

    return response.choices[0].message.content or ""


def ask_researcher(prompt: str) -> str:
    return ask_ollama(
        prompt,
        "You are Foloo's Researcher agent. Gather relevant information, "
        "organize evidence, and distinguish facts from assumptions."
    )


def ask_analyst(prompt: str) -> str:
    return ask_ollama(
        prompt,
        "You are Foloo's Analyst agent. Analyze research, identify patterns, "
        "and explain conclusions."
    )


def ask_writer(prompt: str) -> str:
    return ask_ollama(
        prompt,
        "You are Foloo's Writer agent. Produce a clear, structured final answer "
        "using the research and analysis provided."
    )


def ask_reviewer(prompt: str) -> str:
    return ask_ollama(
        prompt,
        "You are Foloo's independent reviewer. Check completeness, "
        "unsupported claims, factual consistency, and task requirements. "
        "Do not automatically approve the work."
    )

