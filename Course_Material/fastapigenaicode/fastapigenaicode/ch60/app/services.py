from app.llm.service import get_llm_provider
from app.llm.model_router import ModelRouter

async def chat(message: str, task: str):
  llm = get_llm_provider()
  model_router = ModelRouter()
  model = model_router.select_model(task)
  response = await llm.generate(prompt=message, model=model)
  return {"response": response, "model": model}

# # Rule Based and LLM Based Model Routing
# async def chat(message: str):
#   llm = get_llm_provider()
#   model_router = ModelRouter()
#   model = model_router.select_model(message)
#   response = await llm.generate(prompt=message, model=model)
#   return {"response": response, "model": model}