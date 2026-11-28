from core.openai_client import client
import numpy as np

DOCUMENTS = [
    "FastAPI is a modern Python framework.",
    "Django is a batteries included web framework.",
    "Redis is an in-memory database.",
    "Docker is used for containerization.",
    "PostgreSQL is a relational database."
]

async def create_embedding(text: str):
  response = await client.embeddings.create(
    model="text-embedding-3-small",
    input=text
  )
  embedding = response.data[0].embedding
  return embedding

# Helper Function
DOCUMENT_EMBEDDINGS = []
async def load_embeddings():
  DOCUMENT_EMBEDDINGS.clear()
  for document in DOCUMENTS:
    embedding = await create_embedding(document)
    DOCUMENT_EMBEDDINGS.append(
      {
        "text": document,
        "embedding": embedding
      }
    )

def cosine_similarity(vector1, vector2):
  vector1 = np.array(vector1)
  vector2 = np.array(vector2)
  return np.dot(vector1, vector2) / (
    np.linalg.norm(vector1)
    *
    np.linalg.norm(vector2)
  )

async def search(question: str):
  question_embedding = await create_embedding(question)
  best_match = None
  highest_score = -1
  for item in DOCUMENT_EMBEDDINGS:
    score = cosine_similarity(question_embedding, item["embedding"])
    if score > highest_score:
      highest_score = score
      best_match = item["text"]
  return {
        "question": question,
        "match": best_match,
        "score": round(highest_score, 4)
    }