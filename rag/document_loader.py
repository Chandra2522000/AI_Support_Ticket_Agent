
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import MarkdownHeaderTextSplitter


def load_documents():

    file_path = "data/knowledge_base/support_faq.txt"

    loader = TextLoader(file_path, encoding="utf-8")
    documents = loader.load()

    print(f"Loaded {len(documents)} document(s)")

    return documents


def split_documents(documents):

    markdown_splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=[
            ("##", "section")
        ]
    )

    chunks = markdown_splitter.split_text(
        documents[0].page_content
    )

    print(f"Created {len(chunks)} FAQ section chunks")

    return chunks


if __name__ == "__main__":

    documents = load_documents()
    chunks = split_documents(documents)

    for i, chunk in enumerate(chunks):

        print(f"\nCHUNK {i + 1}:")
        print("Section:", chunk.metadata.get("section", "General"))
        print(chunk.page_content)
        print("-" * 50)
