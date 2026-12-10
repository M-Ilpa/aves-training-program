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

Started exploring Hermes and attempted to integrate a locally hosted Ollama model (`qwen2.5-coder:3b`). However, the integration encountered a context-window compatibility limitation (**32K tokens vs. Hermes' 64K minimum**).

Planning to return to the original **Nous Portal** model while setting up Hermes inside **WSL2** instead of Windows, as required by the training plan.

### React AI Chatbot — Chat-React

Built a simple AI chatbot using React and Hermes, connected to an OpenAI-compatible API.

**Features:**
- AI chat interface.
- Streaming responses.
- Conversation history.
- Basic Markdown support.
- Clear chat functionality.
- Configurable model and API endpoint.

**Technologies:** React, JavaScript, CSS, Fetch API.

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