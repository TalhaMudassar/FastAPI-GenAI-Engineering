from fastapi import FastAPI
from app.routers import router as mcp_router

app = FastAPI(
    title="Library MCP Host",
    version="1.0.0",
)

app.include_router(
    mcp_router,
    prefix="/api/mcp",
    tags=["MCP"],
)