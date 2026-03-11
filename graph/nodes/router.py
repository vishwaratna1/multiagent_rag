from langchain_groq import ChatGroq
from config import GROQ_API_KEY, MODEL


def route(state):
    llm = ChatGroq(model=MODEL, api_key=GROQ_API_KEY)
    prompt = f"""Classify this query into exactly one word.
structured   - needs SQL (counts, filters, aggregations on products/orders)
unstructured - needs document search (policies, explanations, procedures)
hybrid       - needs both SQL and document search

Query: {state['query']}
Reply with exactly one word, lowercase."""

    response = llm.invoke(prompt)
    route_val = response.content.strip().lower()
    if route_val not in ["structured", "unstructured", "hybrid"]:
        route_val = "unstructured"
    state["route"] = route_val
    return state
