from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings


def get_retriever():

    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    vectorstore = FAISS.load_local(
        "vectorstore",
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vectorstore.as_retriever()