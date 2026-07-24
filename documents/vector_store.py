from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document

from .embeddings import embedding_model

CHROMA_DB_PATH = "chroma_db"

vector_db = Chroma(
    persist_directory=CHROMA_DB_PATH,
    embedding_function=embedding_model,
)


def save_chunks(chunks):
    documents = []

    for chunk in chunks:
        documents.append(
            Document(
                page_content=chunk
            )
        )

    vector_db.add_documents(documents)
def similarity_search(query, k=3):
    return vector_db.similarity_search(query, k=k)    
