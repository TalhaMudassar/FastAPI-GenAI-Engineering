from openai import AsyncOpenAI
from core.config import settings

client = AsyncOpenAI(api_key=settings.openai_key)


# Zero-Shot: Prompt sent directly without demonstration examples
async def generate_zero_shot(prompt: str) -> str:
    response = await client.responses.create(
        model="gpt-5.4-mini",
        input=prompt,
        max_output_tokens=200,
    )
    return response.output_text.strip()



# Few-Shot: Provides 2+ pattern examples before asking the target prompt
async def generate_few_shot(prompt: str) -> str:
    response = await client.responses.create(
        model="gpt-5.4-mini",
        input=[
            # Example 1
            {
                "role": "user",
                "content": "Write a professional leave request for a medical appointment."
            },
            {
                "role": "assistant",
                "content": (
                    "Subject: Leave Request - Medical Appointment\n\n"
                    "Dear Manager,\n\n"
                    "I am writing to request personal leave on [Date] to attend a scheduled "
                    "medical appointment. I will ensure all pending tasks are handed over prior to my absence.\n\n"
                    "Best regards,\n[Your Name]"
                )
            },
            # Example 2
            {
                "role": "user",
                "content": "Write a professional leave request for annual vacation."
            },
            {
                "role": "assistant",
                "content": (
                    "Subject: Annual Leave Request\n\n"
                    "Dear Manager,\n\n"
                    "I would like to request leave from [Start Date] to [End Date] for my annual vacation. "
                    "I have arranged for [Colleague Name] to cover any urgent client inquiries during this period.\n\n"
                    "Best regards,\n[Your Name]"
                )
            },
            # Target prompt
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_output_tokens=250,  # Guards quota against runaway completions
    )
    return response.output_text.strip()