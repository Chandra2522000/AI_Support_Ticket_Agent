
import os
import sys

# Add project root to Python import path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from langchain_community.vectorstores import FAISS

from rag.document_loader import load_documents, split_documents
from rag.embeddings import get_embedding_model


def create_vector_store():

    print("Loading knowledge base...")

    documents = load_documents()
    chunks = split_documents(documents)

    print("\nLoading embedding model...")

    embedding_model = get_embedding_model()

    print("\nCreating FAISS vector store...")

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embedding_model
    )

    vector_store.save_local("data/faiss_index")

    print("\nFAISS vector store created successfully!")

    return vector_store


if __name__ == "__main__":

    db = create_vector_store()

    query = "I forgot my password. How can I reset it?"

    results = db.similarity_search(query, k=2)

    print("\nSearch Results:\n")

    for result in results:
        print(result.page_content)
        print("-" * 50)

