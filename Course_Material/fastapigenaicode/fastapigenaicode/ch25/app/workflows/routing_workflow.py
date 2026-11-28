from utils import ask_llm
from agents.billing_agent import billing_agent
from agents.technical_agent import technical_agent
from agents.sales_agent import sales_agent

# LLM Based Routing
async def classify_query(query: str):
    prompt = f"""
    Classify this query into one category.

    Categories:

    billing
    technical
    sales

    Query:

    {query}

    Return only category name.
    """
    result = await ask_llm(prompt)
    return result.strip().lower()

async def run_support_workflow(query: str):
    category = await classify_query(query)
    if category == "billing":
        return await billing_agent(query)
    if category == "technical":
        return await technical_agent(query)
    return await sales_agent(query)