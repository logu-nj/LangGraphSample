from app.rag.retriever import get_retriever

retriever = get_retriever()

def retrieve(state):

    question = state["question"]

    docs = retriever.invoke(question)

    return {
        "documents": docs
    }