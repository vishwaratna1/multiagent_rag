from langchain_chroma import Chroma
from embeddings import get_embeddings
from config import CHROMA_PATH, COLLECTION_NAME, TOP_K


def retrieve(state):
    vectorstore = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=CHROMA_PATH
    )
    results = vectorstore.similarity_search(state["query"], k=TOP_K)
    state["vector_chunks"] = [
        {"text": r.page_content, "source": r.metadata.get("source", "unknown")}
        for r in results
    ]
    return state
