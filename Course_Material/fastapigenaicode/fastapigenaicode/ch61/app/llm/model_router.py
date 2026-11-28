MODEL_ROUTES = {
  "openai": {
      "simple": "gpt-4.1-mini",
      "complex": "gpt-5",
    },

    "anthropic": {
      "simple": "claude-haiku-4-5",
      "complex": "claude-sonnet-5",
    },

    "demo": {
      "simple": "demo-4-mini",
      "complex": "demo-5",
    },
}

class ModelRouter:
  def select_model(self, prompt: str, provider: str) -> str:
    provider = provider.lower()

    if provider not in MODEL_ROUTES:
      raise ValueError(
        f"No model configuration found for provider: {provider}"
      )

    if len(prompt) < 200:
      task_type = "simple"
    else:
      task_type = "complex"

    provider_models = MODEL_ROUTES[provider]

    return provider_models[task_type]

  ## Dummy Code - DO not run it
  # def select_provider(self, prompt: str) -> str:
  #   if any(
  #     keyword in prompt.lower() for keyword in ["code", "python", "fastapi"]
  #   ):
  #     return "anthropic"
  #   return "openai"