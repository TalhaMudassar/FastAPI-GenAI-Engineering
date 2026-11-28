# FastAPI Generative AI Engineering

A structured, hands-on repository of **Generative AI and LLM backend engineering patterns** built with **FastAPI**, **Python**, **Pydantic**, and the **OpenAI SDK**.

This repository contains my practical implementations covering core LLM API architecture—from prompt engineering, structured outputs, and async streaming to multi-tool function calling and AI agents—and is actively being expanded into Agentic Workflows, RAG, MCP, Memory, Evaluation, and Guardrails.

---

## Implemented Modules (Sections 1–9)

- [x] **Generative AI & LLM Fundamentals** — Tokenization, context windows, temperature/output control, and open vs. closed model trade-offs.
- [x] **FastAPI & OpenAI SDK Integration** — Modular FastAPI architecture (`routers`, `services`, `schemas`) with secure environment configuration via `pydantic-settings`.
- [x] **Prompt Engineering** — Zero-shot, few-shot, role-based, and production-grade prompts, along with prompt debugging and token optimization.
- [x] **Synchronous vs. Asynchronous OpenAI Clients** — Comparing blocking (`OpenAI`) vs. non-blocking (`AsyncOpenAI`) clients for concurrent FastAPI endpoints.
- [x] **Structured Outputs** — Enforcing strict JSON schemas using Pydantic models, nested schemas, and Enum-based classification.
- [x] **Sync & Async Streaming** — Real-time token streaming for CLI inspection and frontend-ready Server-Sent Events (SSE) async endpoints.
- [x] **Function Calling & Tool Loops** — Single and multi-tool selection, dynamic execution, `tool_choice` control, sequential & parallel tool calls, and autonomous tool-calling loops.
- [x] **AI Agents & ReAct Pattern** — Core AI agent architecture and reasoning-and-acting (ReAct) loop implementations.

## Active Roadmap (In Progress)

- [ ] **Agentic AI Workflows** (Sequential, parallel, LLM/rule/confidence routing, multi-agent, HITL)
- [ ] **Retrieval-Augmented Generation (RAG)** (Embeddings, chunking, similarity search, ChromaDB, conversational RAG)
- [ ] **Model Context Protocol (MCP)** (MCP servers, tools, resources, prompts, FastAPI host integration)
- [ ] **Memory, Evaluation & Guardrails** (Sliding window & long-term memory, prompt/agent/RAG evaluation, input/output/tool guardrails)
- [ ] **Multi-Provider Architecture & Observability** (Provider abstraction, model routing, fallback/retry, latency, token & cost tracking)

---

## Tech Stack

- **Language:** Python 3.12+
- **Backend Framework:** FastAPI, Uvicorn
- **AI / LLM:** OpenAI Python SDK
- **Validation & Settings:** Pydantic, `pydantic-settings`
- **Package Management:** `uv` / `pip`

---

## Local Setup

### 1. Clone the Repository
```bash
git clone [https://github.com/TalhaMudassar/FastAPI-GenAI-Engineering.git](https://github.com/TalhaMudassar/FastAPI-GenAI-Engineering.git)
cd FastAPI-GenAI-Engineering
```

### 2. Navigate to Any Section / Chapter & Install Dependencies
```bash
# Using uv
uv sync

# Or using standard venv & pip
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file inside the chapter/module directory:
```env
OPENAI_API_KEY=your_openai_api_key_here
```

### 4. Run the FastAPI Server
```bash
uv run fastapi dev app/main.py
# Or: uvicorn app.main:app --reload
```
Test the endpoints via Swagger UI at `http://127.0.0.1:8000/docs`.

---

## Contact

**Talha Mudassar**  
Email: talhamudassar200@gmail.com  
LinkedIn: [linkedin.com/in/talhamudassar](https://linkedin.com/in/talhamudassar)  
GitHub: [github.com/TalhaMudassar](https://github.com/TalhaMudassar)