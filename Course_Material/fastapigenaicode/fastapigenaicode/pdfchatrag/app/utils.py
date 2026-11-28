import os
from fastapi import UploadFile
import fitz
import re
from core.openai_client import client
from core.chromadb import collection

UPLOAD_DIRECTORY = "./uploads"
CHUNK_SIZE= 500
CHUNK_OVERLAP = 100
EMBEDDING_MODEL = "text-embedding-3-small"
TOP_K_RESULTS = 3

os.makedirs(UPLOAD_DIRECTORY, exist_ok=True)

async def save_uploaded_file(file: UploadFile):
  file_path = os.path.join(UPLOAD_DIRECTORY, file.filename)
  content = await file.read()
  with open(file_path, "wb") as pdf:
    pdf.write(content)
  return file_path

async def extract_text_from_pdf(file_path: str):
  document = fitz.open(file_path)
  text = ""
  for page in document:
    text += page.get_text()
  document.close()
  return text.strip()

def split_sentences(text: str):
  return re.split(r"(?<=[.!?])\s+", text.strip())

def create_chunks(
    text: str,
    chunk_size: int = CHUNK_SIZE,
    overlap: int = CHUNK_OVERLAP
):
  paragraphs = text.split("\n\n")
  chunks = []
  current_chunk = ""
  for paragraph in paragraphs:
    paragraph = paragraph.strip()
    if not paragraph:
      continue
    if len(paragraph) > chunk_size:
      sentences = split_sentences(paragraph)
    else:
      sentences = [paragraph]
    
    for sentence in sentences:
      if len(current_chunk) + len(sentence) <= chunk_size:
        if current_chunk:
          current_chunk += " "
        current_chunk += sentence
      else:
        if current_chunk:
          chunks.append(current_chunk.strip())
        current_chunk = (
          current_chunk[-overlap:]
          + " "
          + sentence
        )
    if current_chunk:
      chunks.append(current_chunk.strip())

    chunks = [chunk for chunk in chunks if chunk.strip()]
    return chunks
  
async def create_embedding(text: str):
  response = await client.embeddings.create(
    model=EMBEDDING_MODEL,
    input=text
  )
  return response.data[0].embedding

async def create_embeddings(chunks: list[str]):
  embeddings = []
  for chunk in chunks:
    embedding = await create_embedding(chunk)
    embeddings.append(embedding)
  return embeddings

async def add_documents(
    ids: list[str],
    documents: list[str],
    embeddings: list[list[float]],
    metadatas: list[dict]
):
  collection.add(
    ids=ids,
    documents=documents,
    embeddings=embeddings,
    metadatas=metadatas
  )

def document_exists(filename: str):
  results = collection.get(where={"filename":filename}, include=[])
  return len(results["ids"]) > 0

def query_collection(
    embedding: list[float],
    n_result: int
):
  results = collection.query(
    query_embeddings=[embedding],
    n_results=n_result
  )
  return results

async def retrieve_documents(
    question: str, 
    n_results: int = TOP_K_RESULTS
  ):
    print("=" * 60)
    print("Question:")
    print(question)

    embedding = await create_embedding(question)

    print("=" * 60)
    print("Question Embedding Dimension:")
    print(len(embedding))

    results = query_collection(
      embedding=embedding,
      n_result=n_results
    )
    documents = results["documents"][0]

    print("=" * 60)
    print("Retrieved Documents:")
    for index, document in enumerate(documents, start=1):
        print("-" * 60)
        print(f"Document {index}")
        print(document)
        
    return documents