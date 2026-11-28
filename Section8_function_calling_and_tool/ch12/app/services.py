import json
from openai import AsyncOpenAI
from app.core.config import settings
from app.tools import get_weather

client = AsyncOpenAI(api_key=settings.openai_key)

# 1. Map function names to the actual Python functions in tools.py
TOOL_MAPPING = {
    "get_weather": get_weather,
}

# 2. Tell OpenAI what tools exist and what parameters they require
TOOLS = [
    {
        "type": "function",
        "name": "get_weather",
        "description": "Get current weather information for a specific city.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "The name of the city, e.g. Lahore, Karachi, London",
                },
            },
            "required": ["city"],
            "additionalProperties": False,
        },
    }
]


async def ask_question(prompt: str) -> str:
    """
    Executes the complete function calling lifecycle:
    1. Sends user prompt + available tools to OpenAI.
    2. If OpenAI requests a function call, executes it locally in Python.
    3. Sends the tool's result back to OpenAI for the final natural language answer.
    """
    
    # STEP 1: Ask the model
    response = await client.responses.create(
        model="gpt-4.1-mini",  # Fits within the 2.5M daily free token allowance[cite: 2]
        input=prompt,
        tools=TOOLS,
        max_output_tokens=250,  # Guards quota[cite: 2]
    )

    # Check if the model responded with plain text directly (no tool required)
    if response.output_text:
        return response.output_text.strip()

    # STEP 2 & 3: Check for tool calls and execute them
    # We inspect the output items returned by OpenAI
    for item in response.output:
        if item.type == "function_call":
            function_name = item.name
            function_args = json.loads(item.arguments)  # Converts JSON string to Python dict
            call_id = item.call_id

            # Locate and run the Python function from our mapping
            if function_name in TOOL_MAPPING:
                tool_function = TOOL_MAPPING[function_name]
                function_result = tool_function(**function_args)

                # STEP 4: Send the tool execution result back to OpenAI
                second_response = await client.responses.create(
                    model="gpt-4.1-mini",
                    input=[
                        {"role": "user", "content": prompt},
                        # Provide the tool call request
                        {
                            "type": "function_call",
                            "call_id": call_id,
                            "name": function_name,
                            "arguments": item.arguments,
                        },
                        # Provide the actual tool output
                        {
                            "type": "function_call_output",
                            "call_id": call_id,
                            "output": json.dumps(function_result),
                        },
                    ],
                    max_output_tokens=250,
                )

                # Step 5: Return the final conversational answer
                return second_response.output_text.strip()

    return "No valid response could be generated."