import json
from pathlib import Path
from app.agent import run_agent
from app.evaluator import (
    build_evaluation_result,
    evaluate_rules,
    evaluate_with_llm,
)
from app.schemas import (
    AgentEvaluationCase,
    AgentEvaluationReport,
)

DATASET_PATH = Path("app/datasets/agent_tests.json")

def load_dataset() -> list[AgentEvaluationCase]:
  data = json.loads(DATASET_PATH.read_text())
  return [ AgentEvaluationCase(**item) for item in data]

async def evaluate_agent() -> AgentEvaluationReport:
  cases = load_dataset()
  results = []
  for case in cases:
    agent_run = await run_agent(case.input)
    rule_result = evaluate_rules(agent_run=agent_run, case=case)
    judge_result = await evaluate_with_llm(agent_run=agent_run, case=case)
    evaluation_result = build_evaluation_result(
      case=case,
      agent_run=agent_run,
      rule_result=rule_result,
      judge_result=judge_result,
    )
    results.append(evaluation_result)

  total = len(results)

  return AgentEvaluationReport(
        total_tests=total,
        average_score=round(
            sum(
                result.overall_score
                for result in results
            ) / total,
            2,
        ),

        tool_selection=round(
            sum(
                result.tool_selection_score
                for result in results
            ) / total,
            2,
        ),

        tool_arguments=round(
            sum(
                result.tool_arguments_score
                for result in results
            ) / total,
            2,
        ),

        tool_result_usage=round(
            sum(
                result.tool_result_usage_score
                for result in results
            ) / total,
            2,
        ),

        task_completion=round(
            sum(
                result.task_completion_score
                for result in results
            ) / total,
            2,
        ),

        final_answer=round(
            sum(
                result.final_answer_score
                for result in results
            ) / total,
            2,
        ),

        results=results,
    )
