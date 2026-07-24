from langchain_text_splitters import RecursiveCharacterTextSplitter
from .vector_store import similarity_search
from .llm import ask_llm

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

def retrieve_context(question):
    docs = similarity_search(question, k=3)
    return "\n\n".join(doc.page_content for doc in docs)

def build_prompt(question, context):
    return f"""
You are an AI Customer Support Assistant.

Answer ONLY using the provided context.

If the answer is not available, reply:

"I couldn't find that information in the uploaded documents."

Context:
{context}

Question:
{question}

Answer:
"""

def ask_question(question):
    context = retrieve_context(question)
    prompt = build_prompt(question, context)

    response = ask_llm(prompt)

    return response