import chromadb
from chromadb.config import Settings

client = chromadb.PersistentClient(
    path="chromadb",
    settings=Settings(
        anonymized_telemetry=False,
    ),
)
memory_collection = client.get_or_create_collection(
    name="long_term_memory",
)