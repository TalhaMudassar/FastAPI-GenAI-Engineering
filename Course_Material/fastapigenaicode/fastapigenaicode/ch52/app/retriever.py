from app.documents import DOCUMENTS
from app.schemas import RetrievedDocument

def retrieve(query: str) -> list[RetrievedDocument]:
  query_words = set(query.lower().split())
  results = []

  for document in DOCUMENTS:
    document_words = set(document["content"].lower().split())
    if query_words & document_words:
      results.append(
        RetrievedDocument(
          id=document["id"],
          content=document["content"],
        )
      )
  return results