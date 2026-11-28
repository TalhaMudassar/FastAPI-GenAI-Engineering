from app.core.config import settings
from app.llm.service import get_llm_provider
from app.llm.model_router import ModelRouter
async def chat(message: str):

  llm = get_llm_provider()

  provider = settings.llm_provider.lower()

  model_router = ModelRouter()
  model = model_router.select_model(prompt=message, provider=provider)

  response = await llm.generate(prompt=message, model=model)
  return {
    "response": response, 
    "provider": provider, 
    "model": model
    }