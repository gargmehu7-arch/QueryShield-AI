import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError(f".env file nahi mili is path par: {env_path}")

client = genai.Client(api_key=api_key.strip())
MODEL_ID = "gemini-3.5-flash-lite"

def generate_sql(user_question, schema):
    prompt = f"""
    You are an expert SQL data analyst. Given the database schema below, write a valid SQLite SELECT query to answer the user's question.
    Return ONLY the raw SQL query without markdown formatting, backticks, or explanations.

    Database Schema:
    {schema}

    User Question: {user_question}
    """
    response = client.models.generate_content(model=MODEL_ID, contents=prompt)
    return response.text.strip().replace("```sql", "").replace("```", "").strip()

def fix_sql_error(user_question, bad_sql, error_message, schema):
    prompt = f"""
    The following SQLite query failed with an error. Fix the query so it runs properly and answers the user's question.
    Return ONLY the corrected raw SQLite SELECT query without markdown formatting or explanations.

    Database Schema:
    {schema}

    User Question: {user_question}
    Failed SQL: {bad_sql}
    Database Error: {error_message}
    """
    response = client.models.generate_content(model=MODEL_ID, contents=prompt)
    return response.text.strip().replace("```sql", "").replace("```", "").strip()
