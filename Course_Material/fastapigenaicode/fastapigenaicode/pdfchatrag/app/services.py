from fastapi import UploadFile
import uuid
from utils import document_exists, save_uploaded_file, extract_text_from_pdf, create_chunks, create_embeddings, add_documents, retrieve_documents
from core.openai_client import client

async def index_document(file: UploadFile):
  if document_exists(file.filename):
    return 0
  print("=" * 60)
  print("Document:")
  print(file.filename)

  file_path = await save_uploaded_file(file)
  text = await extract_text_from_pdf(file_path)

  print("=" * 60)
  print("Extracted Text:")
  print(text)

  if not text.strip():
    raise ValueError("No text found in PDF")
  
  chunks = create_chunks(text)

  print("=" * 60)
  print("Total Chunks:")
  print(len(chunks))
  for index, chunk in enumerate(chunks, start=1):
    print("-" * 60)
    print(f"Chunk {index}")
    print(chunk)

  embeddings = await create_embeddings(chunks)

  print("=" * 60)
  print("Embeddings Created:")
  print(len(embeddings))
  print("Embedding Dimension:")
  print(len(embeddings[0]))

  ids = [
    str(uuid.uuid4())
    for _ in chunks
  ]
  metadatas = [
    {
      "filename": file.filename
    }
    for _ in chunks
  ]
  await add_documents(
    ids=ids,
    documents=chunks,
    embeddings=embeddings,
    metadatas=metadatas
  )
  print("=" * 60)
  print("Indexing Completed Successfully")
  return len(chunks)


async def ask_question(question: str):
  documents = await retrieve_documents(question)
  context = "\n\n".join(documents)

  print("=" * 60)
  print("Context Sent To LLM:")
  print(context)

  prompt = f"""
    You are a helpful AI assistant.

    Answer ONLY using the given context.

    If the answer is not present in the context,
    reply with:

    "I don't know."

    Context

    {context}

    Question

    {question}
    """
  
  response = await client.responses.create(
    model="gpt-4.1-mini",
    input=prompt
  )
  return {
        "answer": response.output_text,
        "sources": documents
    }