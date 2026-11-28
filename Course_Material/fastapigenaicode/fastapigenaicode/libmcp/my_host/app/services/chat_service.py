import json
from app.core.openai_client import client
from app.schemas import PlannerResponse
from app.services.mcp_service import mcp_service

PLANNER_MODEL = "gpt-4.1-mini"
CHAT_MODEL = "gpt-4.1-mini"

PLANNER_SYSTEM_PROMPT = """
You are the planner of an MCP Host.

Your job is NOT to answer the user.

Your only job is to decide whether the user's request requires an
MCP Tool, Resource or Prompt.

You will receive all available MCP capabilities.

Return ONLY valid JSON.

Tool

{
    "type":"tool",
    "name":"",
    "arguments":{}
}

Resource

{
    "type":"resource",
    "uri":""
}

Prompt

{
    "type":"prompt",
    "name":"",
    "arguments":{}
}

If MCP is not required

{
    "type":"none"
}
"""

class ChatService:
    """
    Main application service.
    """
    async def _planner(
          self,
          prompt: str,
      ) -> PlannerResponse:
          """
          Ask the planner model what should be executed.
          """

          tools = await mcp_service.list_tools()
          resources = await mcp_service.list_resources()
          resource_templates = await mcp_service.list_resource_templates()
          prompts = await mcp_service.list_prompts()
          catalog = f"""
  AVAILABLE TOOLS
  {tools}

  AVAILABLE RESOURCES
  {resources}

  AVAILABLE RESOURCE TEMPLATES
  {resource_templates}

  AVAILABLE PROMPTS
  {prompts}
  """
          response = await client.responses.create(
              model=PLANNER_MODEL,
              input=[
                  {
                      "role": "system",
                      "content": PLANNER_SYSTEM_PROMPT,
                  },
                  {
                      "role": "system",
                      "content": catalog,
                  },
                  {
                      "role": "user",
                      "content": prompt,
                  },
              ],
          )

          try:
              return PlannerResponse.model_validate_json(
                  response.output_text
              )

          except Exception:
              return PlannerResponse(
                  type="none",
              )
          
    async def _generate_answer(
          self,
          question: str,
          context: str,
      ) -> str:
          """
          Generate the final response.
          """
          response = await client.responses.create(
              model=CHAT_MODEL,
              input=f"""
  User Question
  {question}

  MCP Result
  {context}

  Answer the user naturally.
  """,
          )
          return response.output_text

    async def _handle_tool(
          self,
          prompt: str,
          plan: PlannerResponse,
      ) -> dict:
          """
          Execute an MCP Tool.
          """

          result = await mcp_service.call_tool(
              name=plan.name,
              arguments=plan.arguments,
          )

          answer = await self._generate_answer(
              prompt,
              result,
          )

          return {
              "response": answer,
              "mcp_connected": True,
              "source": "tool",
              "mcp_used": {
                  "type": "tool",
                  "name": plan.name,
              },
          }
    
    async def _handle_resource(
        self,
        prompt: str,
        plan: PlannerResponse,
    ) -> dict:
        """
        Read an MCP Resource.
        """

        result = await mcp_service.read_resource(
            uri=plan.uri,
        )

        answer = await self._generate_answer(
            prompt,
            result,
        )

        return {
            "response": answer,
            "mcp_connected": True,
            "source": "resource",
            "mcp_used": {
                "type": "resource",
                "name": plan.uri,
            },
        }

    async def _handle_prompt(
        self,
        prompt: str,
        plan: PlannerResponse,
    ) -> dict:
        """
        Fetch an MCP Prompt.
        """

        result = await mcp_service.get_prompt(
            name=plan.name,
            arguments=plan.arguments,
        )

        answer = await self._generate_answer(
            prompt,
            result,
        )

        return {
            "response": answer,
            "mcp_connected": True,
            "source": "prompt",
            "mcp_used": {
                "type": "prompt",
                "name": plan.name,
            },
        }
    
    async def chat(
          self,
          prompt: str,
      ) -> dict:
          """
          Main chat workflow.
          """

          # If MCP Server is unavailable, answer using only the LLM.
          if not await mcp_service.is_connected():
              response = await client.responses.create(
                  model=CHAT_MODEL,
                  input=prompt,
              )

              return {
                  "response": response.output_text,
                  "mcp_connected": False,
                  "source": "llm",
                  "mcp_used": None,
              }

          # Ask the planner which MCP capability should be used.
          plan = await self._planner(prompt)

          # Normal LLM response.
          if plan.type == "none":

              response = await client.responses.create(
                  model=CHAT_MODEL,
                  input=prompt,
              )

              return {
                  "response": response.output_text,
                  "mcp_connected": True,
                  "source": "llm",
                  "mcp_used": None,
              }

          # Dispatch table.
          handlers = {
              "tool": self._handle_tool,
              "resource": self._handle_resource,
              "prompt": self._handle_prompt,
          }

          handler = handlers.get(plan.type)

          if handler:
              return await handler(
                  prompt,
                  plan,
              )

          response = await client.responses.create(
              model=CHAT_MODEL,
              input=prompt,
          )

          return {
              "response": response.output_text,
              "mcp_connected": True,
              "source": "llm",
              "mcp_used": None,
          }
    
chat_service = ChatService()