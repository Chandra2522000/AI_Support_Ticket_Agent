
import os
import sys

# Add project root to Python import path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from langchain_community.vectorstores import FAISS
from rag.embeddings import get_embedding_model

def get_research_results(customer_query, k=1):

    index_path = "data/faiss_index"

    if not os.path.exists(index_path):
        raise FileNotFoundError(
            "FAISS index not found. Run python rag\\vector_store.py first."
        )

    print("\nResearch Agent: Searching knowledge base...")

    embedding_model = get_embedding_model()

    vector_store = FAISS.load_local(
        index_path,
        embedding_model,
        allow_dangerous_deserialization=True
    )

    results = vector_store.similarity_search(
        customer_query,
        k=k
    )

    research_context = "\n\n".join(
        document.page_content for document in results
    )

    return research_context


if __name__ == "__main__":

    query = "I forgot my password and cannot log in."

    context = get_research_results(query)

    print("\nCustomer Query:")
    print(query)

    print("\nResearch Results:")
    print(context)
