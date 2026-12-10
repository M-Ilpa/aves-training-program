import os
import sys
from dotenv import load_dotenv
from smolagents import CodeAgent, DuckDuckGoSearchTool, LiteLLMModel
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
 
agent = CodeAgent(
    model=model,
    tools=[
        FinalAnswerTool(),
        get_current_time_in_timezone,
        DuckDuckGoSearchTool(),
        check_website_health,
        ask_qwen,
        run_sql_reflection,
        ],
    additional_authorized_imports=["*"],
    max_steps=10,
    verbosity_level=1,
)

def run_app(prompt: str):
    result = agent.run(prompt)
    print(f"\nFinal Answer:\n{result}\n")
    return result


def main():
    # `python app.py "your question"` runs one shot; no argument opens the REPL
    if len(sys.argv) > 1:
        run_app(" ".join(sys.argv[1:]))
        return

    while True:
        user_prompt = input("You: ")
        if user_prompt.strip().lower() in ["exit", "quit"]:
            break
        if not user_prompt.strip():
            continue
        run_app(user_prompt)


if __name__ == "__main__":
    main()

