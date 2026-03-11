import re
from langchain_groq import ChatGroq
from db.setup import get_schema, run_query
from config import GROQ_API_KEY, MODEL


def sql_agent(state):
    llm = ChatGroq(model=MODEL, api_key=GROQ_API_KEY)
    prompt = f"""Given this SQLite schema:
{get_schema()}

Write a single SELECT query for: {state['query']}
Rules: SELECT only, no markdown, no explanation, just the SQL."""

    response = llm.invoke(prompt)
    sql = response.content.strip()
    sql = re.sub(r"```sql|```", "", sql).strip()
    state["sql_result"] = run_query(sql)
    return state
