from openai import AsyncOpenAI

class ModelRouter:
  # def __init__(self, client: AsyncOpenAI):
  #   self.client = client

  def select_model(self, task:str) -> str:
    if task == "simple":
      return "gpt-4.1-mini"
    
    if task == "complex":
      return "gpt-5"

    raise ValueError(f"Unsupported task type: {task}")

# # Rule Based Model Routing
#   def select_model(self, prompt:str) -> str:
#     if len(prompt) < 500:
#       return "gpt-4.1-mini"
#     return "gpt-5"

# # LLM-based classification
#   async def select_model(self, prompt:str) -> str:
#     response = await self.client.responses.create(
#       model="gpt-4.1-mini",
#       input=f"""
# Classify the following user request as either
# simple or complex.

# Return only one word:
# simple
# or
# complex

# User request:
# {prompt}
# """
#     )
#     classification = response.output_text.strip().lower()
#     if classification == "simple":
#       return "gpt-4.1-mini"

#     if classification == "complex":
#       return "gpt-5"
    
#     return "gpt-4.1-mini"