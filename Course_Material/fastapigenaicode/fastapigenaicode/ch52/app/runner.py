import json
from pathlib import Path
from app.evaluator import build_evaluation_result, evaluate_with_llm
from app.rag import run_rag
from app.schemas import RAGEvaluationCase, RAGEvaluationReport

DATASET_PATH = Path("app/datasets/rag_tests.json")

def load_dataset() -> list[RAGEvaluationCase]:
    data = json.loads(DATASET_PATH.read_text())
    return [RAGEvaluationCase(**item) for item in data]

async def evaluate_rag() -> RAGEvaluationReport:
    cases = load_dataset()
    results = []
    for case in cases:
        rag_run = await run_rag(case.question)
        judge_result = await evaluate_with_llm(rag_run=rag_run, case=case)
        evaluation_result = build_evaluation_result(case=case, rag_run=rag_run, judge_result=judge_result)
        results.append(evaluation_result)
    total = len(results)
    return RAGEvaluationReport(
        total_tests=total,
        average_score=round(
            sum(
                result.overall_score
                for result in results
            ) / total,
            2,
        ),
        retrieval_relevance=round(
            sum(
                result.retrieval_relevance
                for result in results
            ) / total,
            2,
        ),
        context_recall=round(
            sum(
                result.context_recall
                for result in results
            ) / total,
            2,
        ),
        context_precision=round(
            sum(
                result.context_precision
                for result in results
            ) / total,
            2,
        ),
        answer_relevance=round(
            sum(
                result.answer_relevance
                for result in results
            ) / total,
            2,
        ),
        faithfulness=round(
            sum(
                result.faithfulness
                for result in results
            ) / total,
            2,
        ),
        answer_correctness=round(
            sum(
                result.answer_correctness
                for result in results
            ) / total,
            2,
        ),
        results=results,
    )