from .vector_store import vector_db
from .llm import llm


def ask_question(question):
    # Retrieve the most relevant chunks
    docs = vector_db.similarity_search(question, k=3)

    context = "\n\n".join(doc.page_content for doc in docs)

    prompt = f"""
You are an AI Customer Support Assistant.

Answer ONLY using the provided context.

If the answer is not present in the context, reply:
"I couldn't find that information in the uploaded documents."

Context:
{context}

Question:
{question}

Answer:
"""

    response = llm.invoke(prompt)

    return response.content