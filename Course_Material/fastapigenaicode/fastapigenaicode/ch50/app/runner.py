import json
from pathlib import Path
from app.core.openai_client import client
from app.schemas import EvaluationCase, PromptEvaluationReport, EvaluationResult
from app.evaluator import evaluate_rules, evaluate_with_llm

from app.evaluator import (
    evaluate_rules,
    evaluate_with_llm,
)

DATASET_PATH = Path(
    "app/datasets/prompts.json"
)

async def generate_response(prompt: str) -> str:
  response = await client.responses.create(
    model="gpt-4.1-mini",
    input=prompt
  )
  return response.output_text

def load_dataset()-> list[EvaluationCase]:
  data = json.loads(DATASET_PATH.read_text())
  return [
    EvaluationCase(**item) for item in data
  ]

async def evaluate_prompt(prompt_template:str, prompt_version:str)->PromptEvaluationReport:
  cases = load_dataset()
  results = []
  for case in cases:
    prompt = prompt_template.format(topic=case.topic)
    response = await generate_response(prompt)

    rule_result = evaluate_rules(response=response, topic=case.topic)

    judge_result = await evaluate_with_llm(question=case.topic, response=response)

    overall_score = (
      judge_result.correctness
      + judge_result.relevance
      + judge_result.clarity
      + judge_result.instruction_following
    )/4

    result = EvaluationResult(
      test_id = case.id,
      prompt_version = prompt_version,
      question = case.topic,
      response = response,
  
      topic_match = rule_result["topic_match"],
      word_limit = rule_result["word_limit"],
  
      correctness = judge_result.correctness,
      relevance = judge_result.relevance,
      clarity = judge_result.clarity,
      instruction_following = judge_result.instruction_following,
  
      overall_score = overall_score,
      reason = judge_result.reason
    )
    results.append(result)

  return build_report(prompt_version=prompt_version, results=results)

def build_report(
    prompt_version: str,
    results: list[EvaluationResult]
) -> PromptEvaluationReport:
  total = len(results)
  average_score = round(
    sum(result.overall_score for result in results)/total, 2
  )
  correctness = round(
    sum(result.correctness for result in results)/total, 2
  )
  relevance = round(
    sum(result.relevance for result in results)/total, 2
  )
  clarity = round(
    sum(result.clarity for result in results)/total, 2
  )
  instruction_following = round(
    sum(result.instruction_following for result in results)/total, 2
  )
  return PromptEvaluationReport(
    prompt_version=prompt_version,
    total_tests=total,
    average_score=average_score,
    correctness=correctness,
    relevance=relevance,
    clarity=clarity,
    instruction_following=instruction_following,
    results=results
  )
