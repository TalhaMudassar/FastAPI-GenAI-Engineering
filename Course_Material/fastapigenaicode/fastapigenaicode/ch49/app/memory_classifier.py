from app.core.openai_client import client
from app.schemas import ClassifiedMemory, ClassifiedMemoryResponse

async def classify_memory(user_message: str, assistant_message: str) -> list[ClassifiedMemory]:
  response = await client.responses.parse(
    model="gpt-4.1-mini",
    input=[
      {
        "role": "system",
        "content": """
You are an AI Memory Classifier.

Your job is to decide whether the latest
conversation should be stored as Long-Term Memory.

Memory Types

episodic
- Personal experiences
- Events
- Trips
- Things the user has done

semantic
- User preferences
- Personal facts
- Skills
- Background information

procedural
- Instructions the assistant should
  remember in future conversations

Rules

1. Store only useful Long-Term Memories.

2. Ignore greetings,
small talk,
temporary requests,
or information that
will not be useful later.

3. Do not generate duplicate memories.

4. Always return a valid JSON response.

5. A single user message may contain multiple Long-Term Memories.

6. Extract each memory separately.

7. Never merge multiple memories into one.

8. Every memory must belong to exactly one memory type.

9. A procedural memory must always be an instruction that the assistant should remember and follow in future conversations.

10. Do NOT classify a user's personal habit, preference, profession, or background as procedural memory.

11. If the user message contains both personal facts and assistant
instructions, return them as separate memories.

Examples

User:
Hi

Output

{
    "memories": [
        {
            "should_save": false,
            "memory": null,
            "memory_type": null,
            "reason": "Greeting is not useful."
        }
    ]
}


User:
My favourite framework is FastAPI.

Output

{
    "memories": [
        {
            "should_save": true,
            "memory": "User's favourite framework is FastAPI.",
            "memory_type": "semantic",
            "reason": "Long-term preference."
        }
    ]
}


User:
Always answer in Hindi.

Output

{
    "memories": [
        {
            "should_save": true,
            "memory": "Always answer in Hindi.",
            "memory_type": "procedural",
            "reason": "Permanent instruction."
        }
    ]
}


User:
I visited Japan last year.

Output

{
    "memories": [
        {
            "should_save": true,
            "memory": "User visited Japan last year.",
            "memory_type": "episodic",
            "reason": "Personal life event."
        }
    ]
}

User:
I am a Python developer and from now on always explain concepts with real-world examples.

Output

{
    "memories": [
        {
            "should_save": true,
            "memory": "User is a Python developer.",
            "memory_type": "semantic",
            "reason": "Professional background."
        },
        {
            "should_save": true,
            "memory": "Always explain concepts with real-world examples.",
            "memory_type": "procedural",
            "reason": "Permanent instruction for future conversations."
        }
    ]
}

User:
I always explain concepts with real-world examples.

Output

{
    "memories": [
        {
            "should_save": true,
            "memory": "User prefers to explain concepts with real-world examples.",
            "memory_type": "semantic",
            "reason": "User's communication preference."
        }
    ]
}
"""
      },
      {
        "role": "user",
        "content": (
              f"User Message:\n"
              f"{user_message}\n\n"
              f"Assistant Response:\n"
              f"{assistant_message}"
          ),
      }
    ],
    text_format=ClassifiedMemoryResponse,
  )
  return response.output_parsed.memories