from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings

texts = [
    "LangGraph is a framework for building AI workflows",
    "LangChain helps build LLM applications",
    "Ollama allows running LLMs locally",
]

embeddings = OllamaEmbeddings(model="nomic-embed-text")

vectorstore = FAISS.from_texts(texts, embeddings)

vectorstore.save_local("vectorstore")

print("Vectorstore created successfully")