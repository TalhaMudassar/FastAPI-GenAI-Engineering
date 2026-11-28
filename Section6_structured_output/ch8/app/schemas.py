from typing import Optional
from pydantic import BaseModel, Field


class Education(BaseModel):
    degree: str = Field(..., description="Degree or program completed", example="BS Computer Science")
    university: str = Field(..., description="Institution or university name", example="Stanford University")


class CandidateInfo(BaseModel):
    name: str = Field(..., description="Full name of the candidate", example="Jane Doe")
    email: Optional[str] = Field(
        default=None,
        description="Candidate email address if provided, otherwise null",
        example="jane.doe@example.com",
    )
    education: Education = Field(..., description="Educational credentials of the candidate")


class PromptRequest(BaseModel):
    prompt: str = Field(
        ...,
        description="Unstructured text containing candidate profile or bio",
        example="Alex has strong experience in Python. He completed his BS in Software Engineering at MIT. Reach him at alex@mit.edu.",
    )