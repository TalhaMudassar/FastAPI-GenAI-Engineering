from app.core.openai_client import client
from app.schemas import (
  AgentEvaluationCase,
  AgentEvaluationResult,
  AgentRun,
  JudgeResult
)
from app.prompts import JUDGE_PROMPT

def check_tool_selection(agent_run: AgentRun, expected_tool: str) -> bool:
  if not agent_run.tool_calls:
    return False

  actual_tool = agent_run.tool_calls[0].tool
  return actual_tool == expected_tool

def check_tool_arguments(agent_run: AgentRun, expected_arguments: dict) -> bool:
  if not agent_run.tool_calls:
    return False

  actual_arguments = agent_run.tool_calls[0].arguments
  return actual_arguments == expected_arguments

def check_task_completion(agent_run: AgentRun) -> bool:
  return bool(agent_run.final_answer.strip())

def evaluate_rules(agent_run: AgentRun, case:AgentEvaluationCase) -> dict:
  return {
    "tool_selection": check_tool_selection(
      agent_run=agent_run,
      expected_tool=case.expected_tool,
    ),
    "arguments_valid": check_tool_arguments(
      agent_run=agent_run,
      expected_arguments=case.expected_arguments,
    ),
    "task_completed": check_task_completion(
      agent_run=agent_run,
    ),
  }

async def evaluate_with_llm(agent_run: AgentRun, case: AgentEvaluationCase) -> JudgeResult:
  trajectory = [step.model_dump() for step in agent_run.trajectory]
  prompt = JUDGE_PROMPT.format(
    user_input = case.input,
    expected_tool=case.expected_tool,
    expected_arguments=case.expected_arguments,
    trajectory=trajectory,
    final_answer=agent_run.final_answer,
  )
  result = await client.responses.parse(
    model="gpt-4.1-mini",
    input=prompt,
    text_format=JudgeResult
  )
  return result.output_parsed

def calculate_overall_score(judge_result: JudgeResult) -> float:
  score = (
    judge_result.tool_selection
    + judge_result.tool_arguments
    + judge_result.tool_result_usage
    + judge_result.task_completion
    + judge_result.final_answer
  ) / 5

  return round(score, 2)

def build_evaluation_result(
    case: AgentEvaluationCase,
    agent_run: AgentRun,
    rule_result: dict,
    judge_result: JudgeResult,
) -> AgentEvaluationResult:
  
  return AgentEvaluationResult(
        test_id=case.id,
        input=case.input,
        trajectory=agent_run.trajectory,

        # Rule-based results.
        tool_selection=rule_result["tool_selection"],
        arguments_valid=rule_result["arguments_valid"],
        task_completed=rule_result["task_completed"],

        # LLM Judge results.
        tool_selection_score=judge_result.tool_selection,
        tool_arguments_score=judge_result.tool_arguments,
        tool_result_usage_score=judge_result.tool_result_usage,
        task_completion_score=judge_result.task_completion,
        final_answer_score=judge_result.final_answer,

        # Overall score.
        overall_score=calculate_overall_score(judge_result),

        # Judge explanation.
        reason=judge_result.reason,
    )