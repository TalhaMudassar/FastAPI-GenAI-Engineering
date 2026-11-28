from app.core.openai_client import client
from app.schemas import (
    JudgeResult,
    WorkflowEvaluationCase,
    WorkflowEvaluationResult,
    WorkflowRun,
)

def check_step_execution(
    workflow_run: WorkflowRun,
    case: WorkflowEvaluationCase,
) -> bool:
    actual_steps = [
        step.name
        for step in workflow_run.steps
    ]
    return all(
        step in actual_steps
        for step in case.expected_steps
    )


def check_step_order(
    workflow_run: WorkflowRun,
    case: WorkflowEvaluationCase,
) -> bool:
    actual_steps = [
        step.name
        for step in workflow_run.steps
    ]
    return actual_steps == case.expected_steps


def check_routing(
    workflow_run: WorkflowRun,
    case: WorkflowEvaluationCase,
) -> bool:
    return workflow_run.route == case.expected_route


def evaluate_rules(
    workflow_run: WorkflowRun,
    case: WorkflowEvaluationCase,
) -> dict:
    return {
        "step_execution": check_step_execution(
            workflow_run,
            case,
        ),
        "step_order": check_step_order(
            workflow_run,
            case,
        ),
        "routing": check_routing(
            workflow_run,
            case,
        ),
    }


async def evaluate_with_llm(
    workflow_run: WorkflowRun,
    case: WorkflowEvaluationCase,
) -> JudgeResult:
    actual_steps = [
        step.model_dump()
        for step in workflow_run.steps
    ]
    prompt = f"""
You are an evaluator for an AI workflow.

Evaluate the complete workflow execution.

USER INPUT:
{case.input}

EXPECTED STEPS:
{case.expected_steps}

EXPECTED ROUTE:
{case.expected_route}

EXPECTED OUTCOME:
{case.expected_outcome}

ACTUAL STEPS:
{actual_steps}

ACTUAL ROUTE:
{workflow_run.route}

FINAL ANSWER:
{workflow_run.final_answer}

Evaluate the workflow from 1 to 5.

1. Step Execution
Were all required workflow steps executed?

2. Step Order
Were the workflow steps executed in the correct order?

3. Routing
Was the correct route selected?

4. Data Flow
Was the required information passed correctly between steps?

5. Intermediate Outputs
Were the intermediate outputs appropriate and useful?

6. Final Outcome
Did the workflow successfully accomplish the expected outcome?

Scoring:

1 = Very poor
2 = Poor
3 = Acceptable
4 = Good
5 = Excellent

Provide a concise explanation for your evaluation.
"""
    response = await client.responses.parse(
        model="gpt-4.1-mini",
        input=prompt,
        text_format=JudgeResult,
    )

    return response.output_parsed


def calculate_overall_score(
    judge_result: JudgeResult,
) -> float:
    score = (
        judge_result.step_execution
        + judge_result.step_order
        + judge_result.routing
        + judge_result.data_flow
        + judge_result.intermediate_outputs
        + judge_result.final_outcome
    ) / 6

    return round(
        score,
        2,
    )


def build_evaluation_result(
    case: WorkflowEvaluationCase,
    workflow_run: WorkflowRun,
    judge_result: JudgeResult,
) -> WorkflowEvaluationResult:
    return WorkflowEvaluationResult(
        test_id=case.id,
        input=case.input,

        steps=workflow_run.steps,

        route=workflow_run.route,

        final_answer=workflow_run.final_answer,

        step_execution=(
            judge_result.step_execution
        ),

        step_order=(
            judge_result.step_order
        ),

        routing=(
            judge_result.routing
        ),

        data_flow=(
            judge_result.data_flow
        ),

        intermediate_outputs=(
            judge_result.intermediate_outputs
        ),

        final_outcome=(
            judge_result.final_outcome
        ),

        overall_score=calculate_overall_score(
            judge_result
        ),

        reason=judge_result.reason,
    )