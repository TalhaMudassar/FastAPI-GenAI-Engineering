import json
from pathlib import Path

from app.evaluator import (
    build_evaluation_result,
    evaluate_with_llm,
)
from app.schemas import (
    WorkflowEvaluationCase,
    WorkflowEvaluationReport,
)
from app.workflow import run_workflow


# Evaluation dataset ka path.
DATASET_PATH = Path(
    "app/datasets/workflow_tests.json"
)


def load_dataset() -> list[WorkflowEvaluationCase]:
    data = json.loads(
        DATASET_PATH.read_text()
    )
    return [
        WorkflowEvaluationCase(**item)
        for item in data
    ]


async def evaluate_workflow() -> WorkflowEvaluationReport:
    cases = load_dataset()
    results = []
    for case in cases:
        workflow_run = await run_workflow(
            case.input
        )
        judge_result = await evaluate_with_llm(
            workflow_run=workflow_run,
            case=case,
        )
        evaluation_result = build_evaluation_result(
            case=case,
            workflow_run=workflow_run,
            judge_result=judge_result,
        )
        results.append(
            evaluation_result
        )
    total = len(results)
    return WorkflowEvaluationReport(
        total_tests=total,
        average_score=round(
            sum(result.overall_score for result in results) / total,
            2,
        ),
        step_execution=round(
            sum(result.step_execution for result in results) / total,
            2,
        ),
        step_order=round(
            sum(result.step_order for result in results) / total,
            2,
        ),
        routing=round(
            sum(result.routing for result in results) / total,
            2,
        ),
        data_flow=round(
            sum(result.data_flow for result in results) / total,
            2,
        ),
        intermediate_outputs=round(
            sum(result.intermediate_outputs for result in results) / total,
            2,
        ),
        final_outcome=round(
            sum(result.final_outcome for result in results) / total,
            2,
        ),
        results=results,
    )