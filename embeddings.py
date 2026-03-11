from langchain_huggingface import HuggingFaceEmbeddings
from config import EMBED_MODEL_NAME


def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name=EMBED_MODEL_NAME,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )
