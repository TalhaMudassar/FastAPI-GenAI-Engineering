from typing import Optional
from pydantic import BaseModel, Field


class CandidateInfo(BaseModel):
    name: str = Field(..., description="Full name of the candidate", example="Jane Doe")
    email: Optional[str] = Field(
        default=None,
        description="Candidate email address if provided, otherwise null",
        example="jane.doe@example.com",
    )
    skills: list[str] = Field(
        ...,
        description="List of technical and professional skills",
        example=["Python", "FastAPI", "Docker"],
    )


class PromptRequest(BaseModel):
    prompt: str = Field(
        ...,
        description="Unstructured text containing candidate profile or bio",
        example="Alex has strong experience in Python, FastAPI, and Docker. Contact him via LinkedIn.",
    )