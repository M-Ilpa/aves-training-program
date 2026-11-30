import os
from dotenv import load_dotenv
from smolagents import CodeAgent,  DuckDuckGoSearchTool, LiteLLMModel, tool, GradioUI
import datetime
import pytz
from tools.final_answer import FinalAnswerTool
from tools.check_website_health import check_website_health



@tool
def get_current_time_in_timezone(timezone: str) -> str:
    """A tool that fetches the current local time in a specified timezone.
    Args:
        timezone: A string representing a valid timezone (e.g., 'America/New_York').
    """
    try:
        tz = pytz.timezone(timezone)
        local_time = datetime.datetime.now(tz).strftime("%Y-%m-%d %H:%M:%S")
        return f"The current local time in {timezone} is: {local_time}"
    except Exception as e:
        return f"Error fetching time for timezone '{timezone}': {str(e)}"


final_answer = FinalAnswerTool() 
search_tool = DuckDuckGoSearchTool()

load_dotenv(override=True)
gemini_key = os.environ.get("GEMINI_API_KEY")

model = LiteLLMModel(
    model_id="gemini/gemini-3.1-flash-lite",
    api_key=gemini_key,
    extra_headers={"x-goog-api-key": gemini_key},
)
 
agent = CodeAgent(
    model=model,
    tools=[final_answer,  get_current_time_in_timezone, search_tool, check_website_health],
    additional_authorized_imports=["*"],
    max_steps=3,
    verbosity_level=1,
)


while True:
    user_prompt = input("You: ")
    if user_prompt.strip().lower() in ["exit", "quit"]:
        break
    if not user_prompt.strip():
        continue

    result = agent.run(user_prompt)
    print(f"\nFinal Answer:\n{result}\n")