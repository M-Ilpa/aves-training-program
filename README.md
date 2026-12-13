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

## Test Cases & Results

### Test Case 1: Sales by Color (Reflection Comparison)

Runs `run_sql_reflection` to query total sales by product color and plots **Initial Output (v1)** vs. **Final Refined Output** side-by-side.

![Test Case 1 — Sales by Color Reflection Comparison](assets/test_1.png)

---

### Test Case 2: Sales by Product Category (Reflection Comparison)

Runs `run_sql_reflection` to compare total sales across product categories between **Initial Output (v1)** and **Final Refined Output**, generating a side-by-side bar comparison and summarizing what changed during reflection.

![Test Case 2 — Sales by Product Category Reflection Comparison](assets/test_2.png)

---