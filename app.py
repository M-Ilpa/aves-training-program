import os
import sys
from dotenv import load_dotenv
from mcp import StdioServerParameters
from smolagents import CodeAgent, DuckDuckGoSearchTool, LiteLLMModel, MCPClient
from tools.final_answer import FinalAnswerTool
from tools.check_website_health import check_website_health
from tools.get_current_time_in_timezone import get_current_time_in_timezone
from tools.ask_qwen import ask_qwen
from tools.sql_reflection import run_sql_reflection

load_dotenv(override=True)
gemini_key = os.environ.get("GEMINI_API_KEY")

if not gemini_key:
    sys.exit("GEMINI_API_KEY is not set. Add it to .env and run again.")

model = LiteLLMModel(
    model_id="gemini/gemini-3.5-flash-lite",
    api_key=gemini_key,
    extra_headers={"x-goog-api-key": gemini_key},
    reasoning_effort="none",
)

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

# Prefer the project venv; fall back to `uv` if it is missing.
venv_python = os.path.join(PROJECT_DIR, ".venv", "Scripts", "python.exe")
if os.path.exists(venv_python):
    server_command, server_args = venv_python, ["mcp_server.py"]
else:
    server_command, server_args = "uv", ["run", "mcp_server.py"]

server_params = StdioServerParameters(
    command=server_command,
    args=server_args,
    cwd=PROJECT_DIR,
    env=os.environ.copy(),
)

base_tools = [
    FinalAnswerTool(),
    get_current_time_in_timezone,
    DuckDuckGoSearchTool(),
    check_website_health,
    ask_qwen,
    run_sql_reflection,
]


def run_app(agent, prompt: str):
    result = agent.run(prompt)
    print(f"\nFinal Answer:\n{result}\n")
    return result


def main():
    # The MCP server is a child process; it stays alive for the whole session.
    with MCPClient(server_params, structured_output=False) as tools:
        print(f"MCP tools: {', '.join(getattr(t, 'name', str(t)) for t in tools)}")

        agent = CodeAgent(
            model=model,
            tools=[*base_tools, *tools],
            max_steps=10,
            verbosity_level=1,

        )

        # `python app.py "your question"` runs one shot; no argument opens the REPL
        if len(sys.argv) > 1:
            run_app(agent, " ".join(sys.argv[1:]))
            return

        while True:
            user_prompt = input("You: ")
            if user_prompt.strip().lower() in ["exit", "quit"]:
                break
            if not user_prompt.strip():
                continue
            run_app(agent, user_prompt)


if __name__ == "__main__":
    main()
