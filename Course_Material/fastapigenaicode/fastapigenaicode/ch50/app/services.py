from app.runner import evaluate_prompt
from app.prompts import PROMPT_V1, PROMPT_V2
from app.schemas import PromptComparison

async def evaluate_prompts():
  v1_report = await evaluate_prompt(prompt_template=PROMPT_V1, prompt_version="v1")
  v2_report = await evaluate_prompt(prompt_template=PROMPT_V2, prompt_version="v2")
  if v1_report.average_score > v2_report.average_score:
    winner = "v1"
  elif v2_report.average_score > v1_report.average_score:
    winner = "v2"
  else:
    winner ="tie"

  comparison = PromptComparison(
    prompt_v1_score=v1_report.average_score,
    prompt_v2_score=v2_report.average_score,
    winner=winner,
  )

  return {
    "comparison": comparison,
    "reports": {
      "v1": v1_report,
      "v2": v2_report,
    },
  }