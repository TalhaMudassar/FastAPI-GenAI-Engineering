from app.core.openai_client import client
from app.retriever import retrieve
from app.schemas import RAGRun

async def run_rag(question: str) -> RAGRun:
  retrieved_documents = retrieve(question)
  context = "\n\n".join(document.content for document in retrieved_documents)
  prompt = f"""
  Answer the user's question using the
  provided context.

  If the answer cannot be found in the context,
  say that you do not have enough information.

  Context:
  {context}

  Question:
  {question}
  """
  response = await client.responses.create(
        model="gpt-4.1-mini",
        input=prompt,
    )
  return RAGRun(
        question=question,
        retrieved_documents=retrieved_documents,
        answer=response.output_text,
    )