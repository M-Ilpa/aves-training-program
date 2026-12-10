import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types
import utils
from smolagents import tool

load_dotenv()
client = genai.Client()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "products.db"))
MODEL_ID = "gemini-3.5-flash-lite" 


def generate_sql_v1(question: str, schema: str) -> str:
    prompt = f"""
    Write a SQLite SELECT query to answer the user's question using the schema below.
    Return ONLY the SQL query with no markdown fences or explanation.

    Schema:
    {schema}

    Question:
    {question}
    """
    response = client.models.generate_content(
        model=MODEL_ID,
        contents=prompt,
        config=types.GenerateContentConfig(temperature=0),
    )
    return response.text.strip().removeprefix("```sql").removesuffix("```").strip()


def reflect_and_refine(question: str, sql_v1: str, df_output, schema: str) -> tuple[str, str]:
    prompt = f"""
    You are a SQL reviewer. Look at the user's question, the SQL query, and the ACTUAL database output.
    Check if the output makes logical sense (for example, sales totals shouldn't be negative).
    If there is an issue, write a better SQLite query. If it is already right, return the original SQL.

    User Question: {question}
    Original SQL: {sql_v1}
    Actual Output:
    {df_output.to_markdown(index=False)}

    Schema:
    {schema}

    Return STRICT JSON with two keys: "feedback" and "refined_sql".
    """
    response = client.models.generate_content(
        model=MODEL_ID,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0,
            response_mime_type="application/json",
        ),
    )
    raw_text = (response.text or "").strip().removeprefix("```json").removesuffix("```").strip()
    try:
        data = json.loads(raw_text)
        feedback = data["feedback"]
        refined_sql = data["refined_sql"]
    except (json.JSONDecodeError, KeyError, TypeError):
        return "Reflection output was not parseable; keeping the previous query.", sql_v1
    return feedback, refined_sql


@tool
def run_sql_reflection(question: str) -> str:
    """Queries the products database with SQLite, reflects on the result to fix logic issues, and returns the final table as Markdown.

    Args:
        question: The user's natural-language question about the products or transactions data.
    """
    schema = utils.get_schema(DB_PATH)
    sql_v1 = generate_sql_v1(question, schema)
    df_v1 = utils.execute_sql(sql_v1, db_path=DB_PATH)
    
    current_sql = sql_v1
    current_df = df_v1
    all_feedback = []

    for step in range(2):
        feedback, next_sql = reflect_and_refine(question, current_sql, current_df, schema)
        all_feedback.append(f"Pass {step + 1}: {feedback}")
        if not next_sql or next_sql.strip() == current_sql.strip(): break
        current_sql = next_sql
        current_df = utils.execute_sql(current_sql, db_path=DB_PATH)

    feedback_text = "\n".join(all_feedback)
    return (
        f"### Initial Output (v1)\n{df_v1.to_markdown(index=False)}\n\n"
        f"### Reflection Feedback\n{feedback_text}\n\n"
        f"### Final Refined Output\n{current_df.to_markdown(index=False)}"
    )