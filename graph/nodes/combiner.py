def combine(state):
    parts = []
    if state.get("sql_result"):
        parts.append(f"SQL Results:\n{state['sql_result']}")
    if state.get("vector_chunks"):
        for i, chunk in enumerate(state["vector_chunks"]):
            parts.append(f"[Source: {chunk['source']}, chunk {i+1}]\n{chunk['text']}")
    state["context"] = "\n\n".join(parts) if parts else "No context retrieved."
    return state
