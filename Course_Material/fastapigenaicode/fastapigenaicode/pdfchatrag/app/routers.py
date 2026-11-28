from fastapi import APIRouter, File, UploadFile
from schemas import UploadDocumentResponse, ChatResponse, ChatRequest
from services import index_document, ask_question
router = APIRouter()

@router.post("/upload", response_model=UploadDocumentResponse)
async def upload_document(
  file: UploadFile = File(...)
  ):
  chunks = await index_document(file)
  if chunks == 0:
    return UploadDocumentResponse(
        filename=file.filename,
        message="Document is already indexed."
    )
  
  return UploadDocumentResponse(
        filename=file.filename,
        message=f"Document indexed successfully. Total chunks: {chunks}"
    )

@router.post("/ask", response_model=ChatResponse)
async def ask(payload: ChatRequest):
  result = await ask_question(payload.question)
  return ChatResponse(
      answer=result["answer"],
      sources=result["sources"]
    )