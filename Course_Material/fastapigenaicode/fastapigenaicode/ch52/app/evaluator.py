from app.core.openai_client import client
from app.schemas import (
  JudgeResult,
  RAGEvaluationCase,
  RAGEvaluationResult,
  RAGRun
)

def check_retrieval_relevance(rag_run: RAGRun, case: RAGEvaluationCase) -> bool:
   retrieved_ids = { document.id for document in rag_run.retrieved_documents }
   expected_ids = set(case.expected_documents)
   return bool(retrieved_ids & expected_ids)

def check_context_recall(rag_run: RAGRun, case: RAGEvaluationCase) -> bool:
   retrieved_ids = { document.id for document in rag_run.retrieved_documents }
   expected_ids = set(case.expected_documents)
   return expected_ids.issubset(retrieved_ids)

def check_context_precision(rag_run: RAGRun, case: RAGEvaluationCase) -> float:
   if not rag_run.retrieved_documents:
      return 0.0

   expected_ids = set(case.expected_documents)

   relevant_documents = sum(
      document.id in expected_ids for document in rag_run.retrieved_documents
   )
   return round( relevant_documents/ len(rag_run.retrieved_documents), 2)

def evaluate_rules(rag_run: RAGRun, case: RAGEvaluationCase) -> dict:
   return {
        "retrieval_relevance": check_retrieval_relevance(
            rag_run=rag_run,
            case=case,
        ),
        "context_recall": check_context_recall(
            rag_run=rag_run,
            case=case,
        ),
        "context_precision": check_context_precision(
            rag_run=rag_run,
            case=case,
        ),
    }

async def evaluate_with_llm(rag_run: RAGRun, case: RAGEvaluationCase) -> JudgeResult:
   retrieved_context = [
      document.model_dump() for document in rag_run.retrieved_documents
   ]

   prompt = f"""
  You are an evaluator for a Retrieval Augmented Generation system.

  Evaluate the RAG execution.

  QUESTION:
  {case.question}

  EXPECTED DOCUMENTS:
  {case.expected_documents}

  REFERENCE ANSWER:
  {case.reference_answer}

  RETRIEVED DOCUMENTS:
  {retrieved_context}

  GENERATED ANSWER:
  {rag_run.answer}

  Evaluate these dimensions from 1 to 5.

  1. Retrieval Relevance
  Are the retrieved documents relevant to the question?

  2. Context Recall
  Did the retrieved documents contain the information
  required to answer the question?

  3. Context Precision
  Are the retrieved documents mostly relevant to the question?

  4. Answer Relevance
  Does the generated answer directly answer the question?

  5. Faithfulness
  Is the generated answer supported by the retrieved context?
  The answer must not contain unsupported claims.

  6. Answer Correctness
  Is the generated answer correct compared with
  the reference answer?

  Scoring:

  1 = Very poor
  2 = Poor
  3 = Acceptable
  4 = Good
  5 = Excellent

  Provide a concise reason for the scores.
  """
   response = await client.responses.parse(
        model="gpt-4.1-mini",
        input=prompt,
        text_format=JudgeResult,
    )
   return response.output_parsed

def calculate_overall_score(judge_result: JudgeResult) -> float:
    score = (
        judge_result.retrieval_relevance
        + judge_result.context_recall
        + judge_result.context_precision
        + judge_result.answer_relevance
        + judge_result.faithfulness
        + judge_result.answer_correctness
    ) / 6

    return round(score, 2)

def build_evaluation_result(
    case: RAGEvaluationCase,
    rag_run: RAGRun,
    judge_result: JudgeResult,
) -> RAGEvaluationResult:

    return RAGEvaluationResult(
        test_id=case.id,
        question=case.question,
        retrieved_documents=rag_run.retrieved_documents,
        answer=rag_run.answer,
        retrieval_relevance=judge_result.retrieval_relevance,
        context_recall=judge_result.context_recall,
        context_precision=judge_result.context_precision,
        answer_relevance=judge_result.answer_relevance,
        faithfulness=judge_result.faithfulness,
        answer_correctness=judge_result.answer_correctness,
        overall_score=calculate_overall_score(judge_result),
        reason=judge_result.reason,
    )