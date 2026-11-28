import uuid
from datetime import datetime, UTC
from app.core.chromadb_client import memory_collection
from app.schemas import ClassifiedMemory

class MemoryService:
  def save_memories(self, user_id: int, memories:list[ClassifiedMemory]) -> None:
    documents = []
    ids = []
    metadatas = []

    for memory in memories:
      if not memory.should_save:
        continue

      documents.append(memory.memory)
      ids.append(str(uuid.uuid4()))
      metadatas.append({
        "user_id": user_id,
        "memory_type": memory.memory_type,
        "created_at": datetime.now(UTC).isoformat()
      })
    if not documents:
      return
    memory_collection.add(
      ids=ids,
      documents=documents,
      metadatas=metadatas
    )

  def search_memories(self, user_id: int, query: str, limit: int = 5) -> list[str]:
    result = memory_collection.query(
      query_texts=[query],
      where={"user_id": user_id},
      n_results=limit
    )
    if not result["documents"]:
      return []
    
    return result["documents"][0]
  
  def get_memories(self, user_id: int) -> list[dict]:
    result = memory_collection.get(where={"user_id": user_id})

    memories = []

    for i in range(len(result["ids"])):
      memories.append(
        {
          "id": result["ids"][i],
          "memory": result["documents"][i],
          "memory_type": result["metadatas"][i]["memory_type"],
          "created_at": result["metadatas"][i]["created_at"]
        }
      )
    return memories
  
  def clear_memories(self, user_id: int) -> None:
    result = memory_collection.get(where={"user_id": user_id})
    if result["ids"]:
      memory_collection.delete(ids=result["ids"])

memory_service = MemoryService()