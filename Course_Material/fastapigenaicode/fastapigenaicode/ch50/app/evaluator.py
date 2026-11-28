from app.core.openai_client import client
from app.schemas import JudgeResult
from app.prompts import JUDGE_PROMPT

# Rule-based evaluation
def check_topic(response: str, topic:str) -> bool:
  return topic.lower() in response.lower()

def check_word_limit(response: str, max_word:int=100) -> bool:
  word_count = len(response.split())
  return word_count <= max_word

def evaluate_rules(response: str, topic: str) -> dict:
  topic_match = check_topic(response=response, topic=topic)
  word_limit = check_word_limit(response=response)
  return {
    "topic_match": topic_match,
    "word_limit": word_limit,
  }

# LLM-as-a-Judge evaluation
async def evaluate_with_llm(question: str, response: str) -> JudgeResult:
  result = await client.responses.parse(
    model = "gpt-4.1-mini",
    input= JUDGE_PROMPT.format(question=question, response=response),
    text_format=JudgeResult
  )
  return result.output_parsed