import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from config import Config


class RAGService:
    """
    Handles:
    1. Loading the university PDF
    2. Splitting into chunks
    3. Creating embeddings
    4. Storing embeddings in ChromaDB
    5. Retrieving relevant chunks
    """

    def __init__(self):

        embeddings = HuggingFaceEmbeddings(
            model_name="BAAI/bge-small-en-v1.5",
            show_progress=True
        )

        self.vector_store = Chroma(
            persist_directory=Config.CHROMA_DB_PATH,
            collection_name=Config.COLLECTION_NAME,
            embedding_function=embeddings
        )

    def process_pdfs(self):

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

        total_chunks = 0

        assets_folder = "./Assets"

        for file in os.listdir(assets_folder):

            if file.endswith(".pdf"):

                pdf_path = os.path.join(assets_folder, file)

                print(f"Processing: {file}")

                loader = PyPDFLoader(pdf_path)

                documents = loader.load()

                chunks = splitter.split_documents(documents)

                self.vector_store.add_documents(chunks)

                print(f"{file} -> {len(chunks)} chunks")

                total_chunks += len(chunks)

        print(f"\nFinished! Added {total_chunks} chunks.")

    def retrieve_documents(
        self,
        query: str
    ):

        retriever = self.vector_store.as_retriever(
            search_kwargs={"k": 3}
        )

        documents = retriever.invoke(query)

        return documents


if __name__ == "__main__":

    rag = RAGService()

    # Run ONLY ONCE after placing your PDF
    rag.process_pdfs()

    # docs = rag.retrieve_documents(
    #     "What is the attendance policy?"
    # )

    # print("\nRetrieved Documents:\n")

    # for doc in docs:
    #     print("----------------------------------------")
    #     print(doc.page_content)