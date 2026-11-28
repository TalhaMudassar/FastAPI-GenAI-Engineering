from core.openai_client import client
import chromadb

chroma_client = chromadb.PersistentClient(path="./chroma_db")

collection = chroma_client.get_or_create_collection(
  name="documents",
  metadata={
    "hnsw:space": "cosine"
  }
)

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

async def index_document():
  existing = collection.count()
  if existing > 0:
    return
  ids = []
  texts = []
  embeddings = []
  for index, document in enumerate(DOCUMENTS):
    embedding = await create_embedding(document)
    ids.append(str(index))
    texts.append(document)
    embeddings.append(embedding)
  collection.add(
    ids = ids,
    documents=texts,
    embeddings=embeddings
  )

async def retrieve(question):
  embedding = await create_embedding(question)
  results = collection.query(query_embeddings=[embedding], n_results=3)
  return results["documents"][0]

async def ask(question):
  documents = await retrieve(question)
  context = "\n".join(documents)
  prompt = f"""
    Context:
    {context}

    Question:
    {question}

    Answer only using the context.
    """
  response = await client.responses.create(
    model="gpt-4.1-mini",
    input=prompt
  )
  return response.output_text