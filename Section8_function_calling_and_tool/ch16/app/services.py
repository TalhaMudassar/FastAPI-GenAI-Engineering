import json
from openai import AsyncOpenAI
from app.core.config import settings
from app.tools import get_weather, calculate

# Registry mapping tool names directly to Python functions
AVAILABLE_TOOLS = {
    "get_weather": get_weather,
    "calculate": calculate,
}

client = AsyncOpenAI(api_key=settings.openai_key)

# Tool specifications provided to OpenAI
TOOLS = [
    {
        "type": "function",
        "name": "get_weather",
        "description": "Get current weather information for a city.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "Name of the city",
                },
            },
            "required": ["city"],
            "additionalProperties": False,
        },
    },
    {
        "type": "function",
        "name": "calculate",
        "description": "Perform mathematical calculations.",
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "Mathematical expression, e.g. 20 * 5",
                },
            },
            "required": ["expression"],
            "additionalProperties": False,
        },
    },
]


async def ask_question(prompt: str) -> str:
    """
    Multiple Tool Execution Lifecycle:
    1. Send prompt with all available tools to the model.
    2. Check if a tool was requested (or if answered directly).
    3. Dynamically route to the selected tool in AVAILABLE_TOOLS.
    4. Send the execution output back using `previous_response_id` for the final text.
    """

    response = await client.responses.create(
        model="gpt-4.1-mini",
        input=prompt,
        tools=TOOLS,
        # tool_choice = "auto",  # Auto Selection (1st option)
        # tool_choice = "required",  # Force a TOOL call (2nd option) in this it gives us answer but it must select tool any .and than give us a answer 
        #another option in this option we use one tool at a time and must specify which tool we are used 
        tool_choice = {
            "type" : "function",
            "name" : "get_weather"            
        }
        max_output_tokens=250,  
    )



    tool_call = response.output[0]
    print(response.output[0])
    
    if tool_call.type  == "message":
        return response.output_text
    
    
    if tool_call.type == "function_call":
        tool_name = tool_call.name
        arguments = json.loads(tool_call.arguments)

        # Route execution to the matching function in the dictionary
        function_to_call = AVAILABLE_TOOLS[tool_name]
        tool_result = function_to_call(**arguments)

        # --- STEP 3: RETURN TOOL OUTPUT TO MODEL ---
        final_response = await client.responses.create(
            model="gpt-4.1-mini",
            previous_response_id=response.id,  # Maintains context of previous call
            max_output_tokens=250,
            input=[
                {
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,  # Variable value (NOT a string literal)
                    "output": json.dumps(tool_result),
                }
            ],
        )

        return final_response.output_text.strip()