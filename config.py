import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """
    Application Configuration
    """

    # Groq API Key
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

    # Chroma Vector Database
    CHROMA_DB_PATH = "./vector_db"

    # Collection Name
    COLLECTION_NAME = "university_collection"

    # University PDF
    PDF_PATH = "./Assets/university_handbook.pdf"

    # LLM Configuration
    MODEL_NAME = "openai/gpt-oss-120b"

    TEMPERATURE = 0.3

    MAX_TOKENS = 1024