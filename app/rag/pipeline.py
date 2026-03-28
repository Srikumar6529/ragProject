import time
from app.rag.retriever import retrieve
from app.rag.generator import generate_answer
from app.eval.metrics import evaluate_response


def run_rag_pipeline(question: str, top_k: int = 3):
    start = time.time()

    retrieved_chunks = retrieve(question, top_k=top_k)
    answer = generate_answer(question, retrieved_chunks)
    latency = time.time() - start

    evaluation = evaluate_response(question, answer, retrieved_chunks)

    return {
        "answer": answer,
        "retrieved_chunks": retrieved_chunks,
        "latency_seconds": round(latency, 3),
        "evaluation": evaluation
    }