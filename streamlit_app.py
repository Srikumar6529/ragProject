import requests
import streamlit as st

API_BASE = "http://127.0.0.1:8000"
REQUEST_TIMEOUT = 60


st.set_page_config(
    page_title="Source-Grounded Document Q&A",
    page_icon="📄",
    layout="wide",
)

st.title("Source-Grounded Document Q&A")
st.caption(
    "A Retrieval-Augmented Generation application built with FastAPI, FAISS, Claude API, and Streamlit."
)


def call_index_api():
    response = requests.post(f"{API_BASE}/index", timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    return response.json()


def call_ask_api(question: str, top_k: int):
    payload = {"question": question, "top_k": top_k}
    response = requests.post(f"{API_BASE}/ask", json=payload, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    return response.json()


def render_sidebar():
    st.sidebar.header("System Controls")
    st.sidebar.write("Use the controls below to index documents and adjust retrieval behavior.")

    top_k = st.sidebar.slider(
        "Top-K Retrieval",
        min_value=1,
        max_value=8,
        value=3,
        help="Number of retrieved chunks passed to the model.",
    )

    if st.sidebar.button("Index Documents", use_container_width=True):
        with st.sidebar:
            with st.spinner("Indexing documents..."):
                try:
                    result = call_index_api()
                    st.success("Documents indexed successfully.")
                    st.json(result)
                except requests.exceptions.RequestException as exc:
                    st.error(f"Unable to reach the backend: {exc}")

    st.sidebar.markdown("---")
    st.sidebar.subheader("Suggested Questions")
    st.sidebar.write("Try asking:")
    st.sidebar.code("What is RAG and how does it work?", language=None)
    st.sidebar.code("Explain different chunking strategies for a RAG workflow.", language=None)
    st.sidebar.code("Why is RAG often preferred over fine-tuning?", language=None)

    return top_k


def render_metrics(result: dict):
    evaluation = result.get("evaluation", {})
    sources = evaluation.get("unique_sources", [])

    metric_col_1, metric_col_2, metric_col_3, metric_col_4 = st.columns(4)
    metric_col_1.metric("Latency (s)", result.get("latency_seconds", "N/A"))
    metric_col_2.metric("Chunks Retrieved", evaluation.get("num_chunks_retrieved", "N/A"))
    metric_col_3.metric("Unique Sources", evaluation.get("num_unique_sources", "N/A"))
    metric_col_4.metric("Support Status", evaluation.get("support_status", "N/A"))

    if sources:
        st.subheader("Sources Used")
        for source in sources:
            st.write(f"- {source}")


def render_retrieved_chunks(chunks: list):
    st.subheader("Retrieved Context")

    if not chunks:
        st.info("No retrieved chunks were returned by the backend.")
        return

    for index, chunk in enumerate(chunks, start=1):
        with st.expander(
            f"Chunk {index} | Source: {chunk.get('source', 'Unknown')} | Vector Distance: {round(chunk.get('score', 0.0), 4)}",
            expanded=(index == 1),
        ):
            st.write(chunk.get("text", ""))


def render_evaluation(result: dict):
    evaluation = result.get("evaluation", {})
    if not evaluation:
        return

    st.subheader("Evaluation Summary")
    st.json(evaluation)


def main():
    top_k = render_sidebar()

    st.markdown("### Ask a Question")
    question = st.text_area(
        "Enter a question about the indexed documents",
        height=120,
        placeholder="Example: Explain how RAG differs from fine-tuning.",
        label_visibility="collapsed",
    )

    ask_col_1, ask_col_2 = st.columns([1, 5])
    submitted = ask_col_1.button("Submit Question", use_container_width=True)
    clear_clicked = ask_col_2.button("Clear", use_container_width=False)

    if clear_clicked:
        st.rerun()

    if submitted:
        if not question.strip():
            st.warning("Please enter a question before submitting.")
            return

        with st.spinner("Generating response..."):
            try:
                result = call_ask_api(question.strip(), top_k)

                st.markdown("### Answer")
                st.write(result.get("answer", "No answer returned."))

                render_metrics(result)

                left_col, right_col = st.columns([2, 1])
                with left_col:
                    render_retrieved_chunks(result.get("retrieved_chunks", []))
                with right_col:
                    render_evaluation(result)

            except requests.exceptions.RequestException as exc:
                st.error(f"Unable to reach the backend: {exc}")


if __name__ == "__main__":
    main()