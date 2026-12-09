from openai import OpenAI


def interpret(summary: str, model: str = "qwen3:8b") -> str:
    client = OpenAI(base_url="http://localhost:11434/v1/", api_key="ollama")
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": summary}],
    )
    return response.choices[0].message.content
