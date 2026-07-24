from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:7b",      # Change to your downloaded model
    temperature=0.2,
)

def ask_llm(prompt):
    response = llm.invoke(prompt)
    return response.content