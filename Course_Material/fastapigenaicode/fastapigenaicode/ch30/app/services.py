from core.openai_client import client

async def create_embedding(text: str):
  response = await client.embeddings.create(
    model="text-embedding-3-small",
    input=text
  )
  embedding = response.data[0].embedding
  return {
        "embedding": embedding,
        "dimensions": len(embedding)
    }