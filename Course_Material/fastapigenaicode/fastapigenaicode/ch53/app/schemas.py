from pydantic import BaseModel, Field

class WorkflowEvaluationCase(BaseModel):
    id: str
    input: str
    expected_steps: list[str]
    expected_route: str
    expected_outcome: str

class WorkflowStep(BaseModel):
    name: str
    output: str

class WorkflowRun(BaseModel):
    input: str
    steps: list[WorkflowStep]
    route: str
    final_answer: str

class JudgeResult(BaseModel):
    step_execution: int = Field(ge=1, le=5)
    step_order: int = Field(ge=1, le=5)
    routing: int = Field(ge=1, le=5)
    data_flow: int = Field(ge=1, le=5)
    intermediate_outputs: int = Field(ge=1, le=5)
    final_outcome: int = Field(ge=1, le=5)
    reason: str

class WorkflowEvaluationResult(BaseModel):
    test_id: str
    input: str
    steps: list[WorkflowStep]
    route: str
    final_answer: str
    step_execution: int
    step_order: int
    routing: int
    data_flow: int
    intermediate_outputs: int
    final_outcome: int
    overall_score: float
    reason: str

class WorkflowEvaluationReport(BaseModel):
    total_tests: int
    average_score: float
    step_execution: float
    step_order: float
    routing: float
    data_flow: float
    intermediate_outputs: float
    final_outcome: float
    results: list[WorkflowEvaluationResult]