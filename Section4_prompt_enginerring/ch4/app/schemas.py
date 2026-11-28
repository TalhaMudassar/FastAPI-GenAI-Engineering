from pydantic import BaseModel, Field


class ProductionPromptRequest(BaseModel):
    role: str = Field(
        ...,
        description="The identity / persona of the AI",
        example="Expert ecommerce copywriter",
    )
    task: str = Field(
        ...,
        description="The core action to execute",
        example="Write a compelling product description for wireless noise-canceling headphones",
    )
    context: str = Field(
        ...,
        description="Background details, audience, or product features",
        example="Target audience: remote workers. Key features: 40-hour battery, active noise cancellation.",
    )
    constraints: str = Field(
        ...,
        description="Guardrails, tone, or word boundaries",
        example="Maximum 150 words. Persuasive tone. Include a call to action. Plain text only.",
    )
    output_format: str = Field(
        ...,
        description="Desired layout or structure",
        example="Catchy headline followed by 3 benefit bullet points and a final CTA line.",
    )


class ProductionPromptResponse(BaseModel):
    response: str