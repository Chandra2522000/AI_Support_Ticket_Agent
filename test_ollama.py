
from langchain_ollama import ChatOllama

# Connect to the local Llama model
llm = ChatOllama(
    model="llama3.2:1b",
    temperature=0.3
)

# Send a test message
response = llm.invoke(
    "You are a customer support assistant. "
    "Explain how to reset a forgotten password in 3 steps."
)

print("\nAI RESPONSE:\n")
print(response.content)
