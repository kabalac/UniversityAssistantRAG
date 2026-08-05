from langchain_core.tools import tool

from services.rag_service import RAGService


@tool
def retrieve_university_documents(query: str):
    """
    Retrieve the most relevant university documents for a given query.
    """

    rag = RAGService()

    documents = rag.retrieve_documents(query)

    return documents