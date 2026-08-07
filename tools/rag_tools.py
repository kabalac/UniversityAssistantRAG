from langchain_core.tools import tool

from services.rag_service import RAGService


@tool
def retrieve_university_documents(query: str):
    """
    Retrieve the most relevant university documents for a given query.

    Returns only the document contents and citation metadata.
    It intentionally hides internal Chroma IDs and other metadata.
    """

    rag = RAGService()

    documents = rag.retrieve_documents(query)

    results = []

    for doc in documents:

        results.append(
            {
                "content": doc.page_content,
                "document": doc.metadata.get("source", "").split("/")[-1],
                "page": doc.metadata.get("page", 0) + 1
            }
        )

    return results