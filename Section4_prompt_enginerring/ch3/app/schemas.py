from pydantic import BaseModel, Field


class RolePromptRequest(BaseModel):
    role: str = Field(..., description="Persona or role assigned to the model", example="Senior Python Developer")
    prompt: str = Field(..., description="User query or task", example="Explain async/await in 3 bullet points.")


class RolePromptResponse(BaseModel):
    role: str
    response: str