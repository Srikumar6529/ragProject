from typing import List, Dict


def evaluate_response(question: str, answer: str, retrieved_chunks: List[Dict]) -> Dict:
    retrieved_sources = list({chunk["source"] for chunk in retrieved_chunks})
    context_chars = sum(len(chunk["text"]) for chunk in retrieved_chunks)

    lowered = answer.lower()

    has_insufficient_info_statement = (
        "do not have enough information" in lowered
        or "don't have enough information" in lowered
        or "not enough information" in lowered
    )

    answer_has_content = len(answer.strip()) > 80

    if has_insufficient_info_statement and answer_has_content:
        support_status = "partially_supported"
    elif has_insufficient_info_statement:
        support_status = "unsupported"
    else:
        support_status = "supported"

    return {
        "num_chunks_retrieved": len(retrieved_chunks),
        "unique_sources": retrieved_sources,
        "num_unique_sources": len(retrieved_sources),
        "retrieved_context_chars": context_chars,
        "support_status": support_status,
        "has_insufficient_info_statement": has_insufficient_info_statement
    }