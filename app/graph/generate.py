from app.llm.model import get_llm

llm = get_llm()

def generate(state):

    question = state["question"]
    docs = state["documents"]

    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
    Answer the question using context.

    Context:
    {context}

    Question:
    {question}
    """

    response = llm.invoke(prompt)

    return {
        "answer": response.content
    }