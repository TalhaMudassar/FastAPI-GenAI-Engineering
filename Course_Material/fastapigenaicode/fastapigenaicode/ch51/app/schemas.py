from pydantic import BaseModel, Field
from typing import Any

class ToolCall(BaseModel):
    tool: str
    arguments: dict[str, Any]

class TrajectoryStep(BaseModel):
    type: str
    content: Any

class AgentRun(BaseModel):
    input: str
    tool_calls: list[ToolCall]
    trajectory: list[TrajectoryStep]
    final_answer: str

class AgentEvaluationCase(BaseModel):
    id: str
    input: str
    expected_tool: str
    expected_arguments: dict[str, Any] = {}

class JudgeResult(BaseModel):
    tool_selection: int = Field(ge=1, le=5)
    tool_arguments: int = Field(ge=1, le=5)
    tool_result_usage: int = Field(ge=1, le=5)
    task_completion: int = Field(ge=1, le=5)
    final_answer: int = Field(ge=1, le=5)
    reason: str

class AgentEvaluationResult(BaseModel):
    test_id: str
    input: str
    trajectory: list[TrajectoryStep]

    tool_selection: bool
    arguments_valid: bool
    task_completed: bool

    tool_selection_score: int
    tool_arguments_score: int
    tool_result_usage_score: int
    task_completion_score: int
    final_answer_score: int

    overall_score: float
    reason: str

class AgentEvaluationReport(BaseModel):
    total_tests: int
    average_score: float

    tool_selection: float
    tool_arguments: float
    tool_result_usage: float
    task_completion: float
    final_answer: float

    results: list[AgentEvaluationResult]