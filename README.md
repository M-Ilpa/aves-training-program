# Aves Training Program — AI Agents

Autonomous Python CLI agent built with `smolagents`, featuring custom tools for real-time website health/latency checks and timezone lookups.

---

## Completed Milestones

**Unit 1: Foundations of Agents**

Hugging Face Agents Course — Fundamentals of Agents Certificate.

![Certificate of Achievement - Fundamentals of Agents](assets/unit1-certificate.png)

---

**Unit 2: Agent Frameworks and Reflection**

Completed the initial framework learning milestone and explored the **Reflection Pattern**, allowing the agent to evaluate and improve its own outputs.

Hugging Face Agents Course — Unit 2.1, with summaries of Units 2.2 and 2.3.

---

**Agentic AI (Andrew Ng)**

Andrew Ng Agentic AI — All modules completed.

---

## Current Focus

### Hermes and MCP

Hermes is now running in WSL2 with the Nous Portal model `solar-mini-4-5:free`. An earlier attempt to run a locally hosted Ollama model didn't work.

---

## Automated weekly sync

Every Friday 17:00 a scheduled job pulls `~/aves-training-program`, commits any real changes as `Hermes: weekly sync <date>`, and pushes. It only watches that WSL clone, so edits made on Windows need to be in it first.

---

## My-smolagent project (MCP server)

The agent is a `smolagents` CLI app. It can also call tools from a separate MCP server (`mcp_server.py`) that it spawns as a child process over stdio.

| Tool | Does |
|---|---|
| `ping_server` | Health check |
| `sql_reflection` | Answers a question about `products.db` with query reflection |
| `website_health` | Checks a site is online: HTTP status, response time, and whether the URL uses HTTPS |
| `current_time` | Current time in a timezone |
| `qwen` | Asks the local Ollama Qwen model |

`app.py` starts the server with the project venv Python, passes the environment, reads the tools with `MCPClient`, and adds them to the `CodeAgent`. Everything runs inside the `with` block because the connection only lives there.

### Running it (uv)

```
uv sync
uv run app.py "your question"
```

`uv` manages the environment through `pyproject.toml`/`uv.lock`. `mcp[cli]<2` is pinned because mcp 2.x renamed `FastMCP` to `MCPServer`, and `smolagents[mcp]` provides `mcpadapt`. Run uv on Windows — the `.venv` is Windows-side and WSL cannot use it.

---

## Test Cases & Results

### Test Case 1: Sales by Color (Reflection Comparison)

Runs `run_sql_reflection` to query total sales by product color and plots **Initial Output (v1)** vs. **Final Refined Output** side-by-side.

![Test Case 1 — Sales by Color Reflection Comparison](assets/test_1.png)

---

### Test Case 2: Sales by Product Category (Reflection Comparison)

Runs `run_sql_reflection` to compare total sales across product categories between **Initial Output (v1)** and **Final Refined Output**, generating a side-by-side bar comparison and summarizing what changed during reflection.

![Test Case 2 — Sales by Product Category Reflection Comparison](assets/test_2.png)

---