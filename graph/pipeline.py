import sqlite3
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.sqlite import SqliteSaver
from graph.state import RAGState
from graph.nodes.router import route
from graph.nodes.sql_agent import sql_agent
from graph.nodes.vector_retriever import retrieve
from graph.nodes.combiner import combine
from graph.nodes.synthesizer import synthesize
from config import DB_PATH


def build_graph():
    g = StateGraph(RAGState)

    g.add_node("router", route)
    g.add_node("sql_agent", sql_agent)
    g.add_node("retrieve", retrieve)
    g.add_node("combine", combine)
    g.add_node("synthesize", synthesize)

    g.set_entry_point("router")

    g.add_conditional_edges("router", lambda s: s["route"], {
        "structured":   "sql_agent",
        "unstructured": "retrieve",
        "hybrid":       "sql_agent",
    })

    g.add_conditional_edges("sql_agent", lambda s: s["route"], {
        "hybrid":     "retrieve",
        "structured": "combine",
    })

    g.add_edge("retrieve", "combine")
    g.add_edge("combine", "synthesize")
    g.add_edge("synthesize", END)

    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    memory = SqliteSaver(conn)
    return g.compile(checkpointer=memory)


graph = build_graph()
