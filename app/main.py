from fastapi import FastAPI
from app.schemas import AskRequest, AskResponse
from app.rag.pipeline import run_rag_pipeline
from app.utils.helpers import index_documents

app = FastAPI(title="RAG Job Project")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/index")
def create_index():
    result = index_documents()
    return result


@app.post("/ask", response_model=AskResponse)
def ask_question(request: AskRequest):
    result = run_rag_pipeline(request.question, request.top_k)
    return result