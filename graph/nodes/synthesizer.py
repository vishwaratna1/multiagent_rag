from langchain_groq import ChatGroq
from config import GROQ_API_KEY, MODEL


def synthesize(state):
    llm = ChatGroq(model=MODEL, api_key=GROQ_API_KEY)
    history_text = ""
    if state.get("history"):
        for msg in state["history"][-6:]:
            history_text += f"{msg['role'].upper()}: {msg['content']}\n"

    prompt = f"""You are a helpful assistant. Answer using the context below.
Cite document sources inline as [Source: filename].
If using SQL results, mention it came from the database.

{f'Conversation so far:{chr(10)}{history_text}' if history_text else ''}

Context:
{state['context']}

Question: {state['query']}
Answer:"""

    response = llm.invoke(prompt)
    state["answer"] = response.content.strip()
    return state
