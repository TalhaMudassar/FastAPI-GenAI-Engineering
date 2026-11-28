from pydantic import BaseModel, Field

class RetrievedDocument(BaseModel):
    id: str
    content: str

class RAGRun(BaseModel):
    question: str
    retrieved_documents: list[RetrievedDocument]
    answer: str

class RAGEvaluationCase(BaseModel):
    id: str
    question: str
    expected_documents: list[str]
    reference_answer: str

class JudgeResult(BaseModel):
    retrieval_relevance: int = Field(ge=1, le=5)
    context_recall: int = Field(ge=1, le=5)
    context_precision: int = Field(ge=1, le=5)
    answer_relevance: int = Field(ge=1, le=5)
    faithfulness: int = Field(ge=1, le=5)
    answer_correctness: int = Field(ge=1, le=5)
    reason: str

class RAGEvaluationResult(BaseModel):
    test_id: str
    question: str

    retrieved_documents: list[RetrievedDocument]
    answer: str

    retrieval_relevance: int
    context_recall: int
    context_precision: int

    answer_relevance: int
    faithfulness: int
    answer_correctness: int

    overall_score: float
    reason: str

class RAGEvaluationReport(BaseModel):
    total_tests: int
    average_score: float

    retrieval_relevance: float
    context_recall: float
    context_precision: float

    answer_relevance: float
    faithfulness: float
    answer_correctness: float

    results: list[RAGEvaluationResult]