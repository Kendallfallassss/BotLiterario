import os
from embeddings import get_embeddings
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from config import (
    BOOKS_PATH,
    VECTOR_DB_PATH,
    CHUNK_SIZE,
    CHUNK_OVERLAP
)

def load_documents():
    documents = []

    for file in os.listdir(BOOKS_PATH):
        if file.endswith(".txt"):
            loader = TextLoader(
                os.path.join(BOOKS_PATH, file),
                encoding="utf-8"
            )
            documents.extend(loader.load())

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    chunks = splitter.split_documents(documents)

    embeddings = get_embeddings()
    vectorstore = FAISS.from_documents(chunks, embeddings)
    vectorstore.save_local(VECTOR_DB_PATH)

    return {
        "documents": len(documents),
        "chunks": len(chunks),
        "status": "Libros cargados correctamente"
    }
