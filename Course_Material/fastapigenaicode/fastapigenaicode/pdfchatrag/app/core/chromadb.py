import chromadb

COLLECTION_NAME = "documents"

chroma_client = chromadb.PersistentClient(path="./chroma_db")

collection = chroma_client.get_or_create_collection(
  name=COLLECTION_NAME,
  metadata={
    "hnsw:space": "cosine"
  }
)