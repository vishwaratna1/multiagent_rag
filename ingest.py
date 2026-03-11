from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from embeddings import get_embeddings
from config import CHROMA_PATH, COLLECTION_NAME


def ingest_docs():
    embeddings = get_embeddings()
    vectorstore = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=CHROMA_PATH
    )
    if vectorstore._collection.count() > 0:
        print("docs already ingested, skipping")
        return

    loader = DirectoryLoader(
        "data/sample_docs/",
        glob="**/*.txt",
        loader_cls=TextLoader
    )
    docs = loader.load()
    chunks = RecursiveCharacterTextSplitter(
        chunk_size=500, chunk_overlap=50
    ).split_documents(docs)

    Chroma.from_documents(
        chunks, embeddings,
        collection_name=COLLECTION_NAME,
        persist_directory=CHROMA_PATH
    )
    print(f"ingested {len(chunks)} chunks from {len(docs)} files")
