from core.openai_client import client
import chromadb
from schemas import ChatMessage

chroma_client = chromadb.PersistentClient(path="./chroma_db")

collection = chroma_client.get_or_create_collection(
  name="documents",
  metadata={
    "hnsw:space": "cosine"
  }
)

DOCUMENTS = [
    "FastAPI is a modern Python framework.",
    "FastAPI supports asynchronous programming.",
    "FastAPI automatically generates OpenAPI documentation.",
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

async def rewrite_question(
    question: str,
    history: list[ChatMessage]
):
  history_text = ""
  for message in history:
    history_text += (
      f"{message.role}: "
      f"{message.content}\n"
    )
  prompt = f"""
  You are an AI assistant.

  Your task is to rewrite the user's
  latest question into a standalone
  question.

  Use the chat history only to resolve
  references like:

  - it
  - they
  - this
  - that
  - he
  - she

  Do NOT answer the question.

  Return ONLY the rewritten question.

  Chat History

  {history_text}

  Current Question

  {question}
  """
  response = await client.responses.create(
    model="gpt-4.1-mini",
    input=prompt
  )
  return response.output_text.strip()

async def ask(question: str , history: list[ChatMessage]):
  standalone_question = await rewrite_question(question, history)
  print("=" * 50)
  print("Original Question:")
  print(question)

  print("=" * 50)
  print("Rewritten Question:")
  print(standalone_question)
  documents = await retrieve(standalone_question)
  context = "\n".join(documents)
  history_text = ""
  for message in history:
    history_text += (
      f"{message.role}: "
      f"{message.content}\n"
    )
  prompt = f"""
  You are a helpful AI assistant.

  Use ONLY the given context.

  If the answer is not available
  in the context,

  reply with

  "I don't know."

  Chat History

  {history_text}

  Context

  {context}

  Current Question

  {standalone_question}
  """
  response = await client.responses.create(
    model="gpt-4.1-mini",
    input=prompt
  )
  return response.output_text

