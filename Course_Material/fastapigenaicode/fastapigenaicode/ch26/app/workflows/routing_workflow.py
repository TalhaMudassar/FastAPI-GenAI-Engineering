from schemas import RouteDecision
from utils import ask_llm
from agents.billing_agent import billing_agent
from agents.technical_agent import technical_agent
from agents.sales_agent import sales_agent
from agents.general_agent import general_agent
from core.openai_client import client

CONFIDENCE_THRESHOLD = 0.70

# Confidence Based Routing
async def classify_query(query: str):
    response = await client.responses.parse(
        model="gpt-4.1-mini",
        input=[
            {
                "role": "developer",
                "content": """
                You are a routing agent.

                Categories:
                - billing
                - technical
                - sales

                Return:
                - category
                - confidence (0 to 1)

                Confidence Rules:
                - Very clear query = 0.90+
                - Somewhat clear = 0.70-0.89
                - Ambiguous query = below 0.70
                """
            },
            {
                "role": "user",
                "content": query
            }
        ],
        text_format=RouteDecision
    )
    return response.output_parsed

async def run_support_workflow(query: str):
    decision = await classify_query(query)

    print("Category:", decision.category)
    print("Confidence:", decision.confidence)

    if decision.confidence < CONFIDENCE_THRESHOLD:
        return await general_agent(query)
    
    if decision.category == "billing":
        return await billing_agent(query)
    
    if decision.category == "technical":
        return await technical_agent(query)
    
    if decision.category == "sales":
        return await sales_agent(query)
    
    return await general_agent(query)