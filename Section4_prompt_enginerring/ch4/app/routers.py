from fastapi import APIRouter
from schemas import ProductionPromptRequest, ProductionPromptResponse
from services import generate_production_response

router = APIRouter()


@router.post("/production-prompt", response_model=ProductionPromptResponse)
async def generate_response(payload: ProductionPromptRequest):
    result = await generate_production_response(
        role=payload.role,
        task=payload.task,
        context=payload.context,
        constraints=payload.constraints,
        output_format=payload.output_format,
    )
    return ProductionPromptResponse(response=result)