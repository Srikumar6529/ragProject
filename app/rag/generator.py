from anthropic import Anthropic
from app.config import ANTHROPIC_API_KEY, CLAUDE_MODEL

client = Anthropic(api_key=ANTHROPIC_API_KEY)


def generate_answer(question: str, contexts: list) -> str:
    context_block = "\n\n".join(
        [f"Source: {c['source']}\nContext: {c['text']}" for c in contexts]
    )

    prompt = f"""
    You are a helpful retrieval-augmented assistant.

    Answer the user's question using only the provided context.
    If the answer is not in the context, say you do not have enough information.
    When possible, mention the source file names used in your answer.
    Keep the answer clear and structured.

    Context:
    {context_block}

    Question:
    {question}
    """

    response = client.messages.create(
        model=CLAUDE_MODEL,
        max_tokens=500,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.content[0].text