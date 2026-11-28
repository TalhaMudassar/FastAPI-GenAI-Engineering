from app.llm.base import LLMProvider

class DemoProvider(LLMProvider):
  async def generate(self, prompt: str, model:str) -> str:
    print("Fallback Provider")
    print("LLM Provider: Demo")
    print(f"Model: {model}")
    return (
            "This is a demo response. "
            f"The selected model was {model}."
        )