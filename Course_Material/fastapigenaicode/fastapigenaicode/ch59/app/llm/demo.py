from app.llm.base import LLMProvider

class DemoProvider(LLMProvider):
  async def generate(self, prompt: str) -> str:
    print("LLM Provider: Demo")
    print("Model: demo-model")
    return (
            "This is a demo response. "
            "The DemoProvider is being used instead of a real LLM."
        )