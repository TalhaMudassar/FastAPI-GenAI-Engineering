from pydantic import BaseModel, Field

class EvaluationCase(BaseModel):
    id: str
    topic: str

class JudgeResult(BaseModel):
    correctness: int = Field(ge=1, le=5)
    relevance: int = Field(ge=1, le=5)
    clarity: int = Field(ge=1, le=5)
    instruction_following: int = Field(ge=1, le=5)
    reason: str

class EvaluationResult(BaseModel):
    test_id: str
    prompt_version: str
    question: str
    response: str

    topic_match: bool
    word_limit: bool

    correctness: int
    relevance: int
    clarity: int
    instruction_following: int

    overall_score: float
    reason: str

class PromptEvaluationReport(BaseModel):
    prompt_version: str
    total_tests: int
    average_score: float
    correctness: float
    relevance: float
    clarity: float
    instruction_following: float
    results: list[EvaluationResult]

class PromptComparison(BaseModel):
    prompt_v1_score: float
    prompt_v2_score: float
    winner: str