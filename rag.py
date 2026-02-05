import os
from langchain_community.vectorstores import FAISS
from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA
from langchain_community.llms import Ollama

from embeddings import get_embeddings
from config import (
    VECTOR_DB_PATH,
    LLM_MODEL,
    LLM_TEMPERATURE,
    TOP_K
)

rag_pipeline = None


def init_vectorstore():
    if not os.path.exists(VECTOR_DB_PATH):
        raise RuntimeError("La base vectorial no ha sido cargada. Ejecute /load primero.")

    embeddings = get_embeddings()
    return FAISS.load_local(
        VECTOR_DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )


def init_llm():
    return Ollama(
        model=LLM_MODEL,
        temperature=LLM_TEMPERATURE
    )


def init_prompt():
    template = """
Eres un bot literario.
Responde únicamente usando el contexto proporcionado.
Si la información no está en los libros, responde:
"No se encontró información en los libros cargados."

Contexto:
{context}

Pregunta:
{question}

Respuesta:
"""
    return PromptTemplate(
        template=template,
        input_variables=["context", "question"]
    )


def build_rag_pipeline():
    vectorstore = init_vectorstore()
    retriever = vectorstore.as_retriever(search_kwargs={"k": TOP_K})
    llm = init_llm()
    prompt = init_prompt()

    return RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff",
        chain_type_kwargs={"prompt": prompt},
        return_source_documents=False
    )


def ask_question(question: str) -> str:
    global rag_pipeline

    if rag_pipeline is None:
        rag_pipeline = build_rag_pipeline()

    result = rag_pipeline({"query": question})
    return result["result"]
