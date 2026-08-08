from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from dotenv import load_dotenv
import os

load_dotenv()

embedding_model = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

try:
    vector_db = QdrantVectorStore.from_existing_collection(
        embedding=embedding_model,
        collection_name="sample_collection",
        url=os.getenv("QDRANT_URL"),
        api_key=os.getenv("QDRANT_API_KEY"),
        timeout=60
    )

except Exception:
    vector_db = QdrantVectorStore.from_documents(
        documents=[],
        embedding=embedding_model,
        collection_name="sample_collection",
        url=os.getenv("QDRANT_URL"),
        api_key=os.getenv("QDRANT_API_KEY"),
        timeout=60
    )